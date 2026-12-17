export function restore(key,defaults){
  try{
    const saved=JSON.parse(localStorage.getItem(key) || '{}')
    if(typeof saved.q!=='string'||typeof saved.genre!=='string'||typeof saved.available!=='boolean'
      ||!['year','rating','title'].includes(saved.sort)||!Array.isArray(saved.wish)
      ||!saved.wish.every(b=>b && typeof b.title==='string' && b.id))return defaults
    return {...defaults,q:saved.q,genre:saved.genre,sort:saved.sort,available:saved.available,wish:saved.wish}
  }catch{return defaults}
}
