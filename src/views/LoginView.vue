<template>
    <h1>用户登录</h1>

<!-- 登录用户 -->
 <form @submit.prevent="handleLogin">
  <p>登录用户</p>
<label>账户：<input v-model="loginUsername" required></label>
<label>密码：<input v-model="loginPassword" required></label>
<button>提交</button>
</form>
<p>{{ loginmessage }}</p>
<p v-if="errorMessage">{{ errorMessage }}</p>

    <RouterLink :to="{name:'register'}">注册账号</RouterLink>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { loginExpenseUser } from '../api/expense.ts'
import { useRouter } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const router=useRouter()
const auth=useAuthStore()

function gotoExpense(){
    router.push({name:'expense'})
}

const loginUsername=ref<string>('')
const loginPassword=ref<string>('')
const loginmessage = ref(window.history.state?.loginMessage ?? '')
const errorMessage = ref('')

function clearLoginForm() {
  loginUsername.value = ''
  loginPassword.value = ''
  loginmessage.value = ''
  errorMessage.value = ''
}

async function handleLogin(){
  loginmessage.value = ''
  try{
    const loginReason =  await loginExpenseUser({
      username:loginUsername.value,
      password:loginPassword.value
    })
    clearLoginForm()
    loginmessage.value=loginReason.message
    auth.setUser(loginReason.username)
    gotoExpense()
  }catch(error){
    errorMessage.value = error instanceof Error ? error.message : '失败'
  }
}
</script>