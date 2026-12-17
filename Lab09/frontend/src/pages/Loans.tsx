import {useState} from 'react'
import {Link} from 'react-router-dom'
import {api} from '../api/client'
import {useFetch} from '../shared/hooks'
import type {Loan} from '../types'
import {Spinner,ErrorBox,EmptyState} from '../components/UI'
export function Loans(){
 const {data,error,retry}=useFetch<Loan[]>('/loans')
 const [msg,show]=useState(''),[busy,set]=useState(false)
 async function close(id:number){
  set(true);show('')
  try{await api('/loans/'+id,{method:'PATCH'});retry()}
  catch(e){show((e as Error).message)}finally{set(false)}
 }
 if(error)return <ErrorBox message={error} retry={retry}/>
 if(!data)return <Spinner/>
 return <><h1>Выдачи</h1>{msg&&<p role="alert">{msg}</p>}
 {!data.length&&<EmptyState>Нет выдач</EmptyState>}
 {data.map(l=><article key={l.id}><Link to={'/books/'+l.book_id}>Книга № {l.book_id}</Link>
 <p>Читатель № {l.user_id} · Срок до {l.due}</p>
 {l.returned?'Возврат '+l.returned:<button disabled={busy} onClick={()=>close(l.id)}>Вернуть</button>}</article>)}</>
}
