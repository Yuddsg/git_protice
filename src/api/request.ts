

export async function ExpenseLink(
    url:string,
    error:string,
    http?:RequestInit,
    ):Promise<Response> {
        const request =await fetch(url,http)
        if (request.status===401){
            window.dispatchEvent(new CustomEvent('session_expired'))
            throw new Error(error)
        }

        if (!request.ok){
            throw new Error(
            '请求失败(HTTP ${response.status})'
            )
        }

        return request

    
}