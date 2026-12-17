const base='https://openlibrary.org'
export class ApiError extends Error{
  constructor(status){
    super(status===404?'Книга не найдена (404)':status>=500?'Сервис временно недоступен (5xx)':status>=400?'Проверьте запрос (4xx)':'Нет связи с библиотекой')
    this.status=status
  }
}
export async function get(path,params,signal){
  try{
    const res=await fetch(base+path+'?'+new URLSearchParams(params),{signal})
    if(!res.ok)throw new ApiError(res.status)
    return await res.json()
  }catch(e){
    if(e.name==='AbortError'||e instanceof ApiError)throw e
    throw new ApiError(0)
  }
}
