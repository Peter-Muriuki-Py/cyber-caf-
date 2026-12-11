import { useState } from 'react';
import axios from 'axios';
import { Form, useNavigate } from 'react-router-dom';


function Login() {
    const [username , setUsername] = useState('');
    const [password, setPassword] = useState('');
    const[error, setError] = useState('');
    const navigate = useNavigate('')
}

const handleLogin = async (e) => {
    e.preventDefault();

    try {
        const res = await axios.post('http://127.0.0.1/8000/api/vi/token', {
            username, password,
        });
        localStorage.setItem('access_token', res.data.access);
        localStorage.setItem('refresh_token', res.data.refresh);
        navigate ('/dashboard');
    }

    catch (err) {
        setError('Invalid username or password');
    }
};

return <Form onSubmit={handleLogin}>
    <h2>Login</h2>
    {error && <p style={{color:'red'}}>{error}</p>}
    <input value={username} onChange={e => setUsername(e.target.value)} placeholder='Username'/>
    <input type='password' value={password}  onChange={e => setPassword(e.target.value)} placeholder='Password'/>
    <button type='submit'>Log In</button>

</Form>

export default Login