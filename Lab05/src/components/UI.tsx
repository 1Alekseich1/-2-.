import type {ButtonHTMLAttributes,ReactNode} from 'react'
interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement>{children:ReactNode}
interface Content {children:ReactNode}
interface Failure {message:string; retry:()=>void}
export function Button(props:ButtonProps){return <button {...props}/>}
export function Badge({children}:Content){return <span className="badge">{children}</span>}
export function Spinner(){return <p role="status">Загрузка…</p>}
export function EmptyState({children}:Content){return <p>{children}</p>}
export function ErrorBox({message,retry}:Failure){
 return <section role="alert">{message}<Button onClick={retry}>Повторить</Button></section>
}
