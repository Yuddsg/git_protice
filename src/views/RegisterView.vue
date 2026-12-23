<script setup lang="ts">
import { ref } from 'vue'
import { creatExpenseUser } from '../api/expense.ts'

const errorMessage = ref('')
const inputUsername=ref<string>('')
const inputPassword=ref<string>('')

function clearRegisterForm() {
  inputUsername.value = ''
  inputPassword.value = ''
  errorMessage.value = ''
}

async function handleCreatUser(){
  try{
    await creatExpenseUser({
      username:inputUsername.value,
      password:inputPassword.value
    })
    clearRegisterForm()
  }catch(error){
    errorMessage.value = error instanceof Error ? error.message : '失败'
  }
}
</script>

<template>
  <h1>用户注册</h1>

<!-- 创建用户 -->
<form @submit.prevent="handleCreatUser">
  <p>注册用户</p>
<label>账户：<input v-model="inputUsername" required></label>
<label>密码：<input v-model="inputPassword" required></label>
<button>提交</button>
</form>
<p v-if="errorMessage">{{ errorMessage }}</p>

  <RouterLink to="/login">返回登录</RouterLink>
</template>
