from secrets import token_hex

base = "/api/v1"
books = base+"/books"
loans = base+"/loans"
sample = {"title":"Солярис","author":"Станислав Лем","genre":"Фантастика","year":1961,"edition_year":2020,"isbn":"9780000000123","copies":1,"rating":4.7}


def create(client, auth):
    r = client.post(books, json=sample, headers=auth[0])
    assert r.status_code == 201, r.text
    return r.json()["id"]


def test_created(client, auth):
    key = create(client, auth)
    assert client.get(f"{books}/{key}").json()["available"] == 1


def test_guest(client):
    assert client.post(books, json=sample).status_code == 401


def test_not_staff(client, auth):
    assert client.post(books, headers=auth[1], json=sample).status_code == 403


def test_missing(client):
    r = client.get(books+"/99999999")
    assert r.status_code == 404
    assert r.json()["request_id"] == r.headers["x-request-id"]


def test_invalid(client, auth):
    r = client.post(books, headers=auth[0], json={**sample, "copies": 0})
    assert r.status_code == 422
    assert r.json()["details"][0]["loc"][-1] == "copies"


def test_duplicate(client, auth):
    create(client, auth)
    assert client.post(books, json=sample, headers=auth[0]).status_code == 409


def test_stock_and_return(client, auth):
    body = {"book_id": create(client, auth)}
    r = client.post(loans, json=body, headers=auth[1])
    assert r.status_code == 201
    assert client.post(loans, json=body, headers=auth[2]).status_code == 409
    url = loans+"/"+str(r.json()["id"])
    assert client.get(url, headers=auth[2]).status_code == 404
    assert client.patch(url, headers=auth[2]).status_code == 404
    assert client.patch(url, headers=auth[1]).status_code == 200
    assert client.post(loans, json=body, headers=auth[2]).status_code == 201


def test_edit_delete(client, auth):
    url = books+"/"+str(create(client, auth))
    assert client.patch(url, json={"copies": 2}, headers=auth[0]).json()["copies"] == 2
    assert client.delete(url, headers=auth[0]).status_code == 204
    assert client.get(url).status_code == 404


def test_session(client):
    email = token_hex(5)+"@example.org"
    password = token_hex(10)+"a1"
    url = base+"/auth"
    r = client.post(url+"/register", json={"email": email, "password": password})
    assert r.status_code == 201 and "password_hash" not in r.json()
    pair = client.post(url+"/token", data={"username": email, "password": password}).json()
    refreshed = client.post(url+"/refresh", json={"refresh_token": pair["refresh_token"]})
    assert refreshed.status_code == 200
    headers = {"Authorization": "Bearer "+refreshed.json()["access_token"]}
    assert client.get(url+"/me", headers=headers).json()["email"] == email
    assert client.post(url+"/refresh", json={"refresh_token": pair["access_token"]}).status_code == 401


def test_filter(client, auth):
    create(client, auth)
    page = client.get(books, params={"q": "лем", "size": 1, "available_only": True}).json()
    assert page["total"] == 1 and page["items"][0]["isbn"] == sample["isbn"]
