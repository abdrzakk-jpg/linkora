

let LOGIN_URL = import.meta.env.VITE_V2_SIGNIN
let SIGNUP_URL = import.meta.env.VITE_V2_SIGNUP


async function sendRequest(url:string, method:string = "POST", body:Object, headers:any){ // pass `remember` with type <string>
    try{

        let response = await fetch(url,{
            method: method,
            headers: headers,
            body:JSON.stringify(body), // auto stringifing to JS-Objects
            credentials: "include" //send with every request
        })
        
        return response

    }catch(exc){
        throw Error(`Error Occured: ${exc}`)
    }
}

async function signinApi(username:string, password:string, remember: boolean){ 
    // send a request to API/signin with required data
    const response = await sendRequest(LOGIN_URL, "POST", {username, password, remember}, { 'Content-Type': 'application/json'})
    return response
}
async function signupApi(email:string, username:string, password: string){ 
    // send a request to API/signup with required data
    const response = await sendRequest(SIGNUP_URL, "POST", {email, username, password}, { 'Content-Type': 'application/json'})
    return response
}

export {signinApi, signupApi}