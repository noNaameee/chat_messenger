import React, { useEffect, useState } from "react";
import Message from "./components/message";
import { useReducer } from "react";
import axios from 'axios';

export default function App() {
  const [name,setName] = useState()
  const [message,setMessage] = useState()
  const [messages,setMessages] = useState([])
  const [socket,setSocket] = useState()
  const [isConnected,setisConnected] = useState(false)
const connect = () =>{
  const socket = new WebSocket(
    `ws://127.0.0.1:8000/ws/${name}`
  )
  socket.onmessage = (event) =>{
    const data = event.data.split('-')
    const username = data[0]
    const message = data[1]
    setMessages(prev=>[{username:username,message:message},...prev])
  }

  axios.get('http://127.0.0.1:8000/get_messages')
  .then(response=>{
    const data = response.data
    const messages = data.map(mess=>{
      const data = mess.split('-')
      const username = data[0]
      const message = data[1]

      return {username:username,message:message}
    })
    setMessages(messages)
  })
  setSocket(socket)
  setisConnected(true)
}
const send_message = () =>{
  socket.send(message)
  setMessage('')
}
if(isConnected)
{
  return (
    <div className="flex h-screen items-center justify-center bg-slate-100 p-4">
      <div className="flex h-[600px] w-full max-w-md flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-lg">
        
        {/* Шапка чата */}
        <header className="flex items-center gap-3 border-b border-slate-200 bg-white px-4 py-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-blue-600 font-semibold text-white">
            C
          </div>
          <div>
            <h1 className="text-sm font-semibold text-slate-800">Chat Group</h1>
          </div>
        </header>

        {/* Пустая область для сообщений */}
        <main className="flex-1 overflow-y-auto bg-slate-50 p-4">
          {
            messages.map(mess=><Message mess={mess} />)
          }
        </main>

        {/* Поле ввода и кнопка внутри единого border */}
        <footer className="border-t border-slate-200 bg-white p-3">
          <div className="flex items-center gap-3 rounded-xl border border-slate-300 bg-slate-50 px-3 py-1.5 transition-all focus-within:border-blue-500 focus-within:ring-2 focus-within:ring-blue-500/20">
            <input
              value={message}
              onChange={e=>setMessage(e.target.value)}
              type="text"
              placeholder="Напишите сообщение..."
              className="flex-1 bg-transparent text-sm text-slate-800 placeholder-slate-400 focus:outline-none"
            />
            <button
              onClick={send_message}
              type="button"
              className="rounded-lg bg-blue-600 px-3.5 py-1.5 text-sm font-medium text-white transition-colors hover:bg-blue-700"
            >
              Отправить
            </button>
          </div>
        </footer>

      </div>
    </div>
  );
}
else{
  return(
    <div>
        <h1>войти в чат</h1>
      <div className="flex items-center gap-3 rounded-xl border border-slate-300 bg-slate-50 px-3 py-1.5 transition-all focus-within:border-blue-500 focus-within:ring-2 focus-within:ring-blue-500/20">
         <input
              value={name}
              onChange={e=>setName(e.target.value)}
              type="text"
              placeholder="Введите имя"
              className="flex-1 bg-transparent text-sm text-slate-800 placeholder-slate-400 focus:outline-none"
              />
            <button
            onClick={connect}
            className="rounded-lg bg-blue-600 px-3.5 py-1.5 text-sm font-medium text-white transition-colors hover:bg-blue-700"
            >
            Войти
            </button>
    </div>
  </div>
  )
}
}