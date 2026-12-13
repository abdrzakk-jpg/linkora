

let LOGIN_URL = import.meta.env.VITE_V2_SIGNIN


async function signinApi(username:string, password:string){
    try{
        // let responseMessage: string = "";
        let body = new URLSearchParams({"username":username, "password":password })
        let response = await fetch(LOGIN_URL,{
            method: 'POST',
            headers: { 
                'Content-Type': 'application/x-www-form-urlencoded',
                'accept': 'application/json'
             },
             body,
             credentials: "include"
        })
        
        return response

    }catch(exc){
        console.warn(exc)
    }
}

export {signinApi}