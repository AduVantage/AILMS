import './style.css'
import type {ReactNode} from 'react'
export const metadata = {title:'AduVantage · Learning studio',description:'Explore guided interactive lessons in analytics, mathematics and physics.'}
export default function Layout({children}:{children:ReactNode}){
  return <html lang="en"><body>{children}</body></html>
}
