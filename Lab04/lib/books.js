export function select(books,{q,genre,available,sort}){
  const term=q.trim().toLowerCase()
  return books.filter(b=>(b.title+' '+b.author).toLowerCase().includes(term)
    && (!genre || b.genre===genre) && (!available || b.available))
    .sort((a,b)=>sort==='title'?a.title.localeCompare(b.title,'ru'):b[sort]-a[sort])
}
export function toggle(items,b){
  return items.some(x=>x.id===b.id)?items.filter(x=>x.id!==b.id):[...items,b]
}
