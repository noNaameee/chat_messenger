import React, { useState } from "react";
import { replace, useNavigate } from "react-router-dom";
import App from "../../App";
const SignIn = () =>{
    const [email,setEmail] = useState()
    const [password,setPassword] = useState()
    const [error,setError] = useState('')
    const [isSignIn,setIsSignIn] = useState(false)
    const [showPassword,setShowPassword] = useState(false)
    const [isLoading,setIsLoading] = useState(false)
    const [hasAccount,sethasAccount] = useState(false)
    const navigate = useNavigate()

    const handleRegister = async (e) =>{
        setIsLoading(true)
        try{
            e.preventDefault()
            setError('')
            if(!email.trim() || !password.trim())
            {
                setError("Пожалуйста введите почту и пароль")
                return
            }
            const response = await fetch('http://localhost:8000/register',{
                method:"POST",
                headers:{"Content-Type":"application/json"},
                credentials:"include",
                body:JSON.stringify({email,password})
            });
            if(!response.ok)
            {
                const errData = await response.json().catch(()=>null)
                throw new Error(
                    errData?.detail || errData?.message || "Неверная почта или пароль"
                )
            }
            setIsSignIn(true)
            navigate('/',{replace:true})
        }
        catch(err)
        {
            setError(err.message || "Ошибка регистрации")
        }
        finally
        {
            setIsLoading(false)
        }
    }
    const login=()=>
    {
        sethasAccount(true)
        navigate('/',{replace:true})
    }
    if(isSignIn || hasAccount)
    {
        return <App/>
    }
    return(
        <>
    <div className="min-h-screen flex items-center justify-center bg-gray-50 px-4">
      <div className="max-w-md w-full bg-white rounded-2xl shadow-lg p-8 space-y-6">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-gray-900">Форма регистрация</h2>
          <p className="mt-1 text-sm text-gray-500">
            Введите email и пароль для продолжения
          </p>
        </div>

        {error && (
          <div className="p-3 text-sm text-red-700 bg-red-50 border border-red-200 rounded-lg">
            {error}
          </div>
        )}

        <form onSubmit={handleRegister} className="space-y-5">
          <div>
            <label
              htmlFor="email"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Email
            </label>
            <input
              id="email"
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="name@example.com"
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
            />
          </div>

          <div>
            <label
              htmlFor="password"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Пароль
            </label>
            <div className="relative">
              <input
                id="password"
                type={showPassword ? "text" : "password"}
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full px-4 py-2.5 pr-20 border border-gray-300 rounded-lg text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
              />
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute inset-y-0 right-3 flex items-center text-xs font-medium text-gray-500 hover:text-gray-700"
              >
                {showPassword ? "Скрыть" : "Показать"}
              </button>
              <a href=""></a>
            </div>
          </div>

          <button
            type="submit"
            disabled={isLoading}
            className="w-full py-2.5 px-4 bg-blue-600 hover:bg-blue-700 disabled:bg-blue-400 text-white font-medium rounded-lg shadow-sm transition cursor-pointer"
          >
            {isLoading ? "Регистрация..." : "Зарегистрироваться"}
          </button>
        </form>
         <form onSubmit={login}>
          <p>Есть аккаунт ?
            <button
            type="submit"
            >Войти</button>
          </p>
        </form>
      </div>
    </div>
  </>
    )
}
export default SignIn;