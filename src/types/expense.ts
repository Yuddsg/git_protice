export  interface Expense {
  id: number;
  amount: number;
  description: string;
  expense_date: string;
}


export type CreateExpenseInput = Omit<Expense, 'id'|'amount'> & {
  amount:string;
}

export interface DateInput{
  start_date?: string | null
  end_date?: string | null
}