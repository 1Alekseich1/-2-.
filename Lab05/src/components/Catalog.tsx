import {useCallback} from 'react'
import type {Book,Filters,Order} from '../types'
import {Badge,Button,Spinner,EmptyState,ErrorBox} from './UI'
import {details} from '../api/client'
import {useLoad} from '../lib/useLoad'
interface Panel {value:Filters; change:(patch:Partial<Filters>)=>void}
export function FiltersPanel({value:f,change}:Panel){
 return <aside><h2>Подбор книги</h2>
 <label className="field">Поиск<input value={f.q} onChange={e=>change({q:e.target.value})}/></label>
 <label className="field">Жанр<select value={f.subject} onChange={e=>change({subject:e.target.value})}><option value="">Все</option><option>Fantasy</option><option>History</option><option>Adventure</option></select></label>
 <label className="field">Порядок<select value={f.sort} onChange={e=>change({sort:e.target.value as Order})}><option value="title">Название</option><option value="rating">Рейтинг</option><option value="new">Год</option></select></label>
 <label><input type="checkbox" checked={f.only} onChange={e=>change({only:e.target.checked})}/> Открытый доступ</label>
 <Button onClick={()=>change({q:'',sort:'title',subject:'',only:false})}>Сбросить</Button></aside>
}
interface Actions {wish:Book[];toggle:(b:Book)=>void;open:(id:string)=>void}
interface Card extends Actions {b:Book}
interface List extends Actions {items:Book[]}
function BookCard({b,wish,toggle,open}:Card){
 return <article>{b.cover_i&&<img width="130" alt="" src={'https://covers.openlibrary.org/b/id/'+b.cover_i+'-M.jpg'}/>}
 <h3>{b.title}</h3><p>{b.author_name?.join(', ')} · {b.first_publish_year}</p>
 <Badge>★ {b.ratings_average?.toFixed(1)??'—'}</Badge>
 <Button onClick={()=>open(b.key)}>Подробнее</Button>
 <Button aria-pressed={wish.some(x=>x.key===b.key)} onClick={()=>toggle(b)}>Хочу прочитать</Button></article>
}
export function BookList({items,...props}:List){
 return items.length?<div className="grid">{items.map(b=><BookCard key={b.key} b={b} {...props}/>)}</div>:<EmptyState>Список пуст</EmptyState>
}
interface DetailProps{id:string}
export function Detail({id}:DetailProps){
 const {data,error,retry}=useLoad(useCallback((s:AbortSignal)=>details(id,s),[id]))
 if(error)return <ErrorBox message={error} retry={retry}/>
 if(!data)return <Spinner/>
 return <article><h2>{data.title}</h2>{typeof data.description==='string'?data.description:data.description?.value||<EmptyState>Нет описания</EmptyState>}</article>
}
