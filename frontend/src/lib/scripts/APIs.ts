import { goto } from "$app/navigation"
import { toast } from "svelte-sonner"


let LOGIN_URL = import.meta.env.VITE_V2_SIGNIN
let SIGNUP_URL = import.meta.env.VITE_V2_SIGNUP
let REFRESH_TOKEN_URL = import.meta.env.VITE_V2_REFRESH_TOKEN


async function sendRequest(url:string, method:string = "POST", body:BodyInit, headers:any={ 'Content-Type': 'application/json'}){ 
    // an improved function that sends credentials with every req that based on, with `401` status code covering with Refreshing Token backend-feature 
    try{
        const serverResponse = await fetch(url,{
            method: method,
            headers: headers,
            body:body,
            credentials: "include" //send cookies with every request
        })

        if (serverResponse.status == 401){
            // if request is unauthorized, try to refresh_token
            const refreshResponse = await fetch(REFRESH_TOKEN_URL,{
                method: "POST",
                headers: headers,
                credentials: "include" 
            })
            if(refreshResponse.status == 401){
                toast.warning("your session was expired !, please Login again")
                goto("/signin")
                return null
            }else{
                return sendRequest(url, method, body, headers) // resend the request & return its val
            }
        }
        return serverResponse
    

    }catch(exc){
        throw new Error(`Delivering Request Failed: ${exc}`)
    }
}

async function signinApi(username:string, password:string, remember: boolean){ 
    // send a request to API/signin with required data
    const response = await sendRequest(LOGIN_URL, "POST", JSON.stringify({username, password, remember}), { 'Content-Type': 'application/json'})
    return response
}
async function signupApi(email:string, username:string, password: string){ 
    // send a request to API/signup with required data
    const response = await sendRequest(SIGNUP_URL, "POST", JSON.stringify({email, username, password}), { 'Content-Type': 'application/json'})
    return response
}

async function refresh_token(){ 
    // acctually, no thing sent in request-body except the Cookies, which is the needed
    // const response = await sendRequest(REFRESH_TOKEN_URL, "POST", JSON.stringify({}), { 'Content-Type': 'application/json'})
    // return response
}

export {sendRequest, signinApi, signupApi, refresh_token}


// eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjMzIiwiZXhwIjoxNzk3NDU2NDc3fQ.Xf4mQFcXjxsr5ctWdI1s_mm8VlG3XUgtGpyTnS8hddA
// eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjMzIiwiZXhwIjoxNzk3NDU2NzM2fQ.YYOFTnAN-rbZH7x9tKeMJBDPbGuhCzndKLl3ZAm247U