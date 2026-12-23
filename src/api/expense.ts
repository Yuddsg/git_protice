import { ref } from 'vue'
import type { Expense,CreateExpenseInput,DateInput,ExpenseSearchResult,ExpenseUser,ExpenseLogin} from '../types/expense.ts'

import {ExpenseLink} from './request.ts'


export const expenses = ref<Expense[]>([]);



/* 当前用户 */
export async function getUsername():Promise<{username:string}|null> {
  const response = await ExpenseLink('/api/expense/user/cookie',"未登录")
  return response.json()
}

/* 读取账单数据 */
export async function getExpenses(input:DateInput):Promise<ExpenseSearchResult> {
    const response =await ExpenseLink('/api/expense/search',"未登录",{
      method:'POST',
      headers:{'content-type':'application/json'},
      body:JSON.stringify(input)
      
    })
  return await response.json()
}

/* 写入账单数据 */
export async function createExpense(input: CreateExpenseInput): Promise<void> {
  await ExpenseLink('/api/expense', '未登录', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(input)
  })
}

/* 删除账单 */
export async function deleteExpense(id: number): Promise<void> {
  await ExpenseLink(`/api/expense/${id}`, '未登录', {
    method: 'DELETE'
  })
}

/* 更新账单 */
export async function updateExpense(id: number, input: CreateExpenseInput): Promise<void> {
  await ExpenseLink(`/api/expense/${id}`, '未登录', {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(input)
  })
}

/* 创建用户 */
export async function creatExpenseUser(input: ExpenseUser) {
  await ExpenseLink('/api/expense/user', '创建用户失败', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(input)
  })
}

/* 登录 */
export async function loginExpenseUser(input: ExpenseUser): Promise<ExpenseLogin> {
  const response = await ExpenseLink('/api/expense/user/login', '用户名或密码错误', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(input)
  })
  return response.json()
}

/* 退出登录 */
export async function logoutExpenseUser(): Promise<void> {
  const response = await ExpenseLink('/api/expense/user/logout', '未登录', {
    method: 'POST'
  })
  return response.json()
}
