export const el=id=>document.getElementById(id)
export function node(tag,text){
  const n=document.createElement(tag)
  n.textContent=text
  return n
}
export function cards(target,items,wish){
  target.replaceChildren()
  if(!items.length)target.append(node('p','Пока пусто. Измените условия поиска или добавьте книгу.'))
  for(const b of items){
    const article=node('article','')
    const liked=wish.some(x=>x.id===b.id)
    const button=node('button',liked?'Убрать из списка':'Хочу прочитать')
    button.dataset.id=b.id
    button.setAttribute('aria-pressed',String(liked))
    const img=node('img','')
    img.src=b.image||'cover'+((Number(b.id)||1)-1)%6+'.svg'
    img.alt=''
    img.width=132
    article.append(img,node('h3',b.title),node('p',b.author+' · '+b.year),
      node('p',b.genre+' · ★ '+b.rating+' · '+(b.available?'Доступна':'Нет в наличии')))
    if(b.url){
      const a=node('a','Подробнее')
      a.href=b.url
      article.append(a)
    }
    article.append(button)
    target.append(article)
  }
}
