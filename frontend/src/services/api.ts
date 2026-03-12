import axios from 'axios';

// Connects to the FastAPI backend running on port 8000
export const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});
