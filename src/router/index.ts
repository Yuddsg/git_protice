import LoginView from "../views/LoginView.vue";
import ExpenseView from "../views/ExpenseView.vue";
import RegisterView from "../views/RegisterView.vue";

import { createWebHistory,createRouter } from "vue-router";

const router=createRouter({
    history:createWebHistory(),
    routes:[
        {
            path:'/',
            redirect:({name:'login'})
        },
        {
            path:'/login',
            name:'login',
            component:LoginView
        },
        {
            path:'/register',
            name:'register',
            component:RegisterView
        },
        {
            path:'/expense',
            name:'expense',
            component:ExpenseView
        },
    ]
})

export default router