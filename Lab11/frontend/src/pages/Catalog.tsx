import {Link,useSearchParams,useNavigate} from 'react-router-dom'
import {useBooks} from '../shared/hooks'
import {useAuth} from '../shared/session'
import {Spinner,ErrorBox,EmptyState,Badge} from '../components/UI'
import type {Book} from '../types'
import {useState} from 'react'
function storage(id:number){return 'wish:'+id}
function read(id:number):Book[]{
 try{const a=JSON.parse(localStorage.getItem(storage(id))||'[]');return Array.isArray(a)?a:[]}catch{return []}
}
interface Props {items:Book[];saved?:boolean}
function Cards({items,saved}:Props){
 const {user}=useAuth(),go=useNavigate()
 const [list,set]=useState(()=>read(user?.id||0))
 function toggle(b:Book){
  if(!user){go('/login');return}
  const next=list.some(x=>x.id===b.id)?list.filter(x=>x.id!==b.id):[...list,b]
  set(next);localStorage.setItem(storage(user.id),JSON.stringify(next))
 }
 const books=saved?list:items
 if(!books.length)return <EmptyState>{saved?'Добавляйте книги из каталога':'Совпадений нет. Измените фильтры.'}</EmptyState>
 return <div className="grid">{books.map(b=><article key={b.id}>
 <Badge>{b.genre} · ★ {b.rating}</Badge>
 <h2><Link to={'/books/'+b.id}>{b.title}</Link></h2><p>{b.author} · {b.year}</p>
 <p>Свободно {b.available} из {b.copies}</p>
 <button aria-pressed={list.some(x=>x.id===b.id)} onClick={()=>toggle(b)}>{list.some(x=>x.id===b.id)?'Убрать из списка':'Хочу прочитать'}</button>
 </article>)}</div>
}
export function Wishlist(){return <><h1>Мой список</h1><Cards items={[]} saved/></>}
export function Catalog(){
 const [p,set]=useSearchParams()
 const {user}=useAuth()
 function update(key:string,v:string){
  const next=new URLSearchParams(p)
  if(v)next.set(key,v);else next.delete(key)
  if(key!=='page')next.delete('page')
  set(next,{replace:true})
 }
 const {data,error,retry}=useBooks(p.toString())
 return <><h1>Каталог книг</h1><div className="layout">
 <aside><h2>Фильтры</h2>
 <label className="field">Поиск<input value={p.get('q')||''} onChange={e=>update('q',e.target.value)}/></label>
 <label className="field">Жанр<input value={p.get('genre')||''} onChange={e=>update('genre',e.target.value)}/></label>
 <label className="field">Сортировка<select value={p.get('sort')||'title'} onChange={e=>update('sort',e.target.value)}>
 <option value="title">Название</option><option value="year">Год</option><option value="rating">Рейтинг</option></select></label>
 <label><input type="checkbox" checked={p.get('available_only')==='true'} onChange={e=>update('available_only',e.target.checked?'true':'')}/> В наличии</label>
 <button onClick={()=>set({})}>Сбросить</button></aside>
 <section>{error?<ErrorBox message={error} retry={retry}/>:!data?<Spinner/>:<>
 <Badge>Найдено · {data.total}</Badge><Cards key={user?.id||0} items={data.items}/>
 <nav><button disabled={data.page<=1} onClick={()=>update('page',String(data.page-1))}>Назад</button>{data.page}
 <button disabled={data.page*data.size>=data.total} onClick={()=>update('page',String(data.page+1))}>Далее</button></nav></>}</section></div></>
}
