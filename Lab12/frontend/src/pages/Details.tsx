import {useState} from 'react'
import {api} from '../api/client'
import {useNavigate} from 'react-router-dom'
import {Link,useParams} from 'react-router-dom'
import {useFetch} from '../shared/hooks'
import {BookForm} from '../features/BookForm'
import {Spinner,ErrorBox} from '../components/UI'
import {useAuth} from '../shared/session'
import type {Book} from '../types'
interface Props {edit?:boolean}
export function Details({edit}:Props){
 const go=useNavigate(),[busy,set]=useState(false),[msg,show]=useState('')
 async function issue(id:number){
  set(true)
  try{await api('/loans',{method:'POST',body:JSON.stringify({book_id:id,days:14})});go('/loans')}
  catch(e){show((e as Error).message)}finally{set(false)}
 }
 const {bookId}=useParams(),{user}=useAuth()
 const {data:b,error,retry}=useFetch<Book>('/books/'+bookId)
 if(error)return <ErrorBox message={error} retry={retry}/>
 if(!b)return <Spinner/>
 if(edit)return <BookForm book={b}/>
 return <article><h1>{b.title}</h1><h2>{b.author}</h2>
 <p>{b.genre} · {b.year} · Издание {b.edition_year}</p><p>ISBN {b.isbn} · ★ {b.rating}</p>
 <p>Свободно {b.available} из {b.copies}</p>
 {user?.role==='librarian'&&<Link to="edit">Редактировать</Link>}
 {msg&&<p role="alert">{msg}</p>}
 {user?<button disabled={busy||!b.available} onClick={()=>issue(b.id)}>Взять на 14 дней</button>:<Link to="/login" state={{from:'/books/'+b.id}}>Войти для выдачи</Link>}
 </article>
}
