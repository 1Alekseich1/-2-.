import {get,ApiError} from './client.js'
export async function search({q,page,genre,available,sort},signal){
  const params={q,limit:20,page,fields:'key,title,author_name,first_publish_year,subject,ratings_average,cover_i,ebook_access',
    sort:{title:'title',year:'new',rating:'rating'}[sort]}
  if(genre)params.subject=genre
  if(available)params.ebook_access='public'
  const data=await get('/search.json',params,signal)
  return {total:data.numFound,items:data.docs.map(b=>({
    id:b.key,title:b.title,author:b.author_name?.join(', ')||'Неизвестный автор',
    year:b.first_publish_year||'—',genre:b.subject?.[0]||'Без жанра',
    rating:b.ratings_average?.toFixed(1)||'—',available:b.ebook_access==='public',
    image:b.cover_i?'https://covers.openlibrary.org/b/id/'+b.cover_i+'-M.jpg':'',
    url:'book.html?id='+encodeURIComponent(b.key)
  }))}
}
export async function details(id,signal){
  if(!/^\/works\/OL\d+W$/.test(id))throw new ApiError(404)
  const book=await get(id+'.json',{},signal)
  const authors=await Promise.all((book.authors||[]).slice(0,3).map(a=>get(a.author.key+'.json',{},signal)))
  return [book.title,authors.map(a=>a.name).join(', '),book.description?.value||book.description||'Нет описания']
}
