import {Link,useParams} from 'react-router-dom'
import {useFetch} from '../shared/hooks'
import {BookForm} from '../features/BookForm'
import {Spinner,ErrorBox} from '../components/UI'
import {useAuth} from '../shared/session'
import type {Book} from '../types'
interface Props {edit?:boolean}
export function Details({edit}:Props){
 const {bookId}=useParams(),{user}=useAuth()
 const {data:b,error,retry}=useFetch<Book>('/books/'+bookId)
 if(error)return <ErrorBox message={error} retry={retry}/>
 if(!b)return <Spinner/>
 if(edit)return <BookForm book={b}/>
 return <article><h1>{b.title}</h1><h2>{b.author}</h2>
 <p>{b.genre} · {b.year} · Издание {b.edition_year}</p><p>ISBN {b.isbn} · ★ {b.rating}</p>
 <p>Свободно {b.available} из {b.copies}</p>
 {user?.role==='librarian'&&<Link to="edit">Редактировать</Link>}
 </article>
}
