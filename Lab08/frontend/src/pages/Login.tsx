import {useAuth} from '../shared/session'
import {useNavigate,useLocation} from 'react-router-dom'
export function Login(){
 const {setUser}=useAuth(),go=useNavigate(),loc=useLocation()
 return <><h1>Учебный вход</h1><button onClick={()=>{
 setUser({id:1,email:'demo@example.org',role:'librarian'});go(loc.state?.from||'/books')
 }}>Войти как библиотекарь</button></>
}
