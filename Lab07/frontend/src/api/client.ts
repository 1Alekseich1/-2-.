import seed from './seed.json'
import {ApiError} from './error'
import type {Book} from '../types'
// Локальный транспорт до подключения FastAPI.
export async function api<T>(path:string,init:RequestInit={}):Promise<T>{
 await new Promise(resolve=>setTimeout(resolve,180))
 init.signal?.throwIfAborted()
 const [route,query]=path.split('?')
 const id=Number(route.split('/')[2])
 const items:Book[]=JSON.parse(localStorage.getItem('catalog6')||'null')??seed
 if(init.body){
  const b=JSON.parse(String(init.body))
  if(items.some(x=>x.isbn===b.isbn&&x.id!==id))throw new ApiError(409,'ISBN уже существует')
  if(b.title==='Тест 422')throw new ApiError(422,'Недопустимое название',[{loc:['body','title'],msg:'Замените тестовое название'}])
  const book={...b,id:id||Date.now(),available:b.copies}
  localStorage.setItem('catalog6',JSON.stringify([...items.filter(x=>x.id!==id),book]))
  return book
 }
 if(route!=='/books'){
  const b=items.find(x=>x.id===id)
  if(!b)throw new ApiError(404,'Книга не найдена')
  return b as T
 }
 const p=new URLSearchParams(query),page=Number(p.get('page')||1),size=12
 const sort=p.get('sort')
 const list=items.filter(b=>(b.title+' '+b.author).toLowerCase().includes((p.get('q')||'').toLowerCase())
  &&(!p.get('genre')||b.genre===p.get('genre'))&&(!p.get('available_only')||b.available>0))
  .sort((a,b)=>sort==='year'||sort==='rating'?b[sort]-a[sort]:a.title.localeCompare(b.title))
 return {items:list.slice((page-1)*size,page*size),total:list.length,page,size} as T
}
