import {afterEach,expect,test,vi} from 'vitest'
import {cleanup,fireEvent,render,screen} from '@testing-library/react'
import {MemoryRouter} from 'react-router-dom'
import {BookForm} from './features/BookForm'
import {ErrorBox} from './components/UI'
afterEach(cleanup)
test('отправка пустой формы показывает ошибку ISBN',async()=>{
 render(<MemoryRouter><BookForm/></MemoryRouter>)
 fireEvent.click(screen.getByRole('button',{name:'Сохранить'}))
 await screen.findByText('Введите 10 или 13 цифр')
 expect(screen.getByLabelText('ISBN').getAttribute('aria-invalid')).toBe('true')
})
test('повтор после сетевой ошибки вызывает новую попытку',()=>{
 const retry=vi.fn()
 render(<ErrorBox message="Нет сети" retry={retry}/>)
 expect(screen.getByRole('alert').textContent).toContain('Нет сети')
 fireEvent.click(screen.getByRole('button',{name:'Повторить'}))
 expect(retry).toHaveBeenCalledTimes(1)
})
