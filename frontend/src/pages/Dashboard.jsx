import { useEffect, useState } from "react";
import api from '../api/client';

function Dashboard() {
    const [transactions, setTransactions] = useState([])

    useEffect (() => {
        api.get('transactions/')
        .then(res => setTransactions(res.data))
        .catch(err => console.error('Failed to load transactions', err));
    }, []);

    return (
        <div>
            <h2>Recent transactions</h2>
            <ul>
                {transactions.map(t =>(
                    <li key={t.id}>{t.service} - ksh.{t.amount} {t.payment_method} {t.mpesa_code} {t.timestamp} {t.user}</li>
                ))}
            </ul>
        </div>
        
    );
}
console.log(localStorage.getItem('access_token'))
export default Dashboard
