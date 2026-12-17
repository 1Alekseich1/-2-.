import {useCallback,useState} from 'react'
import {FiltersPanel,BookList,Detail} from '../components/Catalog'
import {Badge,Button,Spinner,ErrorBox,EmptyState} from '../components/UI'
import type {Filters,Book} from '../types'
import {search} from '../api/client'
import {useLoad} from '../lib/useLoad'
function read():Book[]{
 try{const a=JSON.parse(localStorage.getItem('wish5')||'[]');return Array.isArray(a)?a:[]}catch{return []}
}
export default function App(){
 const [f,set]=useState<Filters>({q:'Verne',subject:'',only:false,sort:'title',page:1})
 const [wish,save]=useState(read)
 const [id,open]=useState('')
 const {data,error,retry}=useLoad(useCallback((s:AbortSignal)=>f.q.trim().length<2?Promise.resolve({docs:[],numFound:0}):search(f,s),[f]),350)
 function toggle(b:Book){
  const next=wish.some(x=>x.key===b.key)?wish.filter(x=>x.key!==b.key):[...wish,b]
  save(next);localStorage.setItem('wish5',JSON.stringify(next))
 }
 const actions={wish,toggle,open}
 return <div className="shell"><header><strong>BookNest</strong><a href="#wish">Мой список <Badge>{wish.length}</Badge></a></header>
 <main><h1>Каталог книг</h1>
 {id?<><Button onClick={()=>open('')}>К каталогу</Button><Detail id={id}/></>:
 <div className="layout"><FiltersPanel value={f} change={v=>set({...f,...v,page:1})}/>
 <section>{error?<ErrorBox message={error} retry={retry}/>:!data?<Spinner/>:!data.docs.length?<EmptyState>Уточните запрос (от двух букв)</EmptyState>:<>
 <h2>Найдено <Badge>{data.numFound}</Badge></h2><BookList items={data.docs} {...actions}/>
 <nav><Button disabled={f.page===1} onClick={()=>set({...f,page:f.page-1})}>Назад</Button>{f.page}
 <Button disabled={f.page*20>=data.numFound} onClick={()=>set({...f,page:f.page+1})}>Далее</Button></nav></>}</section></div>}
 <section id="wish"><h2>Мой список</h2><BookList items={wish} {...actions}/></section></main><footer>Книжный клуб</footer></div>
}
