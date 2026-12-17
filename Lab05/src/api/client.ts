import type {Filters,Search,Details} from '../types'
async function get<T>(path:string,signal:AbortSignal):Promise<T>{
 const r=await fetch('https://openlibrary.org'+path,{signal})
 if(!r.ok)throw Error(r.status===404?'Книга не найдена':r.status>=500?'Сбой библиотеки':'Проверьте запрос')
 return r.json()
}
export function search(f:Filters,signal:AbortSignal){
 const p=new URLSearchParams({q:f.q,sort:f.sort,page:String(f.page),limit:'20',fields:'key,title,author_name,first_publish_year,cover_i,ratings_average,ebook_access'})
 if(f.only)p.set('ebook_access','public')
 if(f.subject)p.set('subject',f.subject)
 return get<Search>('/search.json?'+p,signal)
}
export const details=(id:string,s:AbortSignal)=>get<Details>(id+'.json',s)
