import {defineStore} from 'pinia'
import {ref,computed} from 'vue'


export const useAuthStore = defineStore('auth',()=>{
    const username =ref('')

    const isLoggedIn=computed(()=>{
        return username.value!==''
    })

    function setUser(name:string){
        username.value=name
    }

    function clearUser(){
        username.value=''
    }


    return{
        username,
        isLoggedIn,
        setUser,
        clearUser
    }
})