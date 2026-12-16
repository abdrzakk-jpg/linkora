

export function load({cookies}){
    const remember = cookies.get("remember")

    return {
        remember:remember
    } 
}