import {useContext,useState} from 'react'
import {BrowserRouter,Routes,Route,NavLink,Outlet,Navigate,useLocation} from 'react-router-dom'
import {AuthContext,ThemeContext,useAuth} from '../shared/session'
import {BookForm} from '../features/BookForm'
import {Catalog,Wishlist} from '../pages/Catalog'
import {Details} from '../pages/Details'
import {Login} from '../pages/Login'
import type {User} from '../types'
interface Guard {staff?:boolean}
function RequireAuth({staff}:Guard){
 const {user}=useAuth(),loc=useLocation()
 if(!user)return <Navigate to="/login" state={{from:loc.pathname+loc.search}} replace/>
 return staff&&user.role!=='librarian'?<h1>Требуется роль библиотекаря</h1>:<Outlet/>
}
function Layout(){
 const {user,setUser}=useAuth(),theme=useContext(ThemeContext)
 return <div className="shell" data-theme={theme.dark?'dark':'light'}>
 <header><strong>BookNest</strong><nav><NavLink to="/books" end>Каталог</NavLink>
 <NavLink to="/wishlist">Мой список</NavLink>
 {user?.role==='librarian'&&<NavLink to="/books/new">Добавить книгу</NavLink>}
 {user?<button onClick={()=>setUser(null)}>Выйти · {user.email}</button>:<NavLink to="/login">Войти</NavLink>}
 <button onClick={theme.toggle}>{theme.dark?'Светлая':'Тёмная'} тема</button></nav></header>
 <main><Outlet/></main><footer>BookNest · Книжный клуб</footer></div>
}
export default function App(){
 const [user,setUser]=useState<User|null>(null)
 const [dark,set]=useState(false)
 return <AuthContext.Provider value={{user,setUser}}><ThemeContext.Provider value={{dark,toggle:()=>set(!dark)}}>
 <BrowserRouter><Routes><Route element={<Layout/>}>
 <Route index element={<Navigate to="/books" replace/>}/><Route path="books" element={<Catalog/>}/>
 <Route path="books/:bookId" element={<Details/>}/><Route path="login" element={<Login/>}/>
 <Route element={<RequireAuth/>}><Route path="wishlist" element={<Wishlist/>}/></Route>
 <Route element={<RequireAuth staff/>}><Route path="books/new" element={<BookForm/>}/><Route path="books/:bookId/edit" element={<Details edit/>}/></Route>
 <Route path="*" element={<h1>404 · Страница не найдена</h1>}/>
 </Route></Routes></BrowserRouter></ThemeContext.Provider></AuthContext.Provider>
}
