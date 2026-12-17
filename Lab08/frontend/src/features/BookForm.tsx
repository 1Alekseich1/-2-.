import {useForm} from 'react-hook-form'
import {z} from 'zod'
import {zodResolver} from '@hookform/resolvers/zod'
import {useNavigate} from 'react-router-dom'
import type {Book} from '../types'
import {api} from '../api/client'
import {ApiError} from '../api/error'
const year=z.coerce.number().int().min(1).max(new Date().getFullYear())
const schema=z.object({
 title:z.string().trim().min(2).max(160),author:z.string().trim().min(2).max(100),
 genre:z.string().trim().min(2).max(50),isbn:z.string().regex(/^(?:\d{10}|\d{13})$/,'Введите 10 или 13 цифр'),
 year,edition_year:year,copies:z.coerce.number().int().min(1).max(500),rating:z.coerce.number().min(0).max(5)
}).refine(b=>b.edition_year>=b.year,{path:['edition_year'],message:'Издание не может предшествовать первой публикации'})
type Values=z.infer<typeof schema>
const labels={title:'Название',author:'Автор',genre:'Жанр',isbn:'ISBN',year:'Год первой публикации',edition_year:'Год издания',copies:'Экземпляры',rating:'Рейтинг (0–5)'}
interface Props {book?:Book}
export function BookForm({book}:Props){
 const go=useNavigate()
 const {register,handleSubmit,setError,formState:{errors,isSubmitting}}=useForm<Values>({
  resolver:zodResolver(schema),defaultValues:book??{copies:1,rating:0}
 })
 async function submit(values:Values){
  try{
   const b=await api<Book>(book?'/books/'+book.id:'/books',{method:book?'PATCH':'POST',body:JSON.stringify(values)})
   go('/books/'+b.id)
  }catch(e){
   if(e instanceof ApiError&&e.status===409&&e.message.includes('ISBN'))setError('isbn',{message:e.message})
   else if(e instanceof ApiError&&e.status===422&&e.details.length){
    for(const d of e.details){
     const key=String(d.loc.at(-1))
     setError(key in labels?key as keyof Values:'root',{message:d.msg})
    }
   }else setError('root',{message:(e as Error).message})
  }
 }
 return <form onSubmit={handleSubmit(submit)} noValidate><h1>{book?'Редактирование':'Новая книга'}</h1>
 {(Object.keys(labels) as (keyof Values)[]).map(k=><div className="field" key={k}>
 <label htmlFor={k}>{labels[k]}</label>
 <input id={k} {...register(k)} aria-invalid={!!errors[k]} aria-describedby={k+'-error'}/>
 <span id={k+'-error'}>{errors[k]&&<span role="alert">{errors[k]?.message}</span>}</span></div>)}
 {errors.root&&<p role="alert">{errors.root.message}</p>}<button disabled={isSubmitting}>Сохранить</button></form>
}
