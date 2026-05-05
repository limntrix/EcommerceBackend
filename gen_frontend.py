import os

base_dir = "frontend/src"

pages_dir = os.path.join(base_dir, "pages")
components_dir = os.path.join(base_dir, "components")

os.makedirs(pages_dir, exist_ok=True)
os.makedirs(components_dir, exist_ok=True)

files = {
    "index.css": """@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  margin: 0;
  font-family: 'Inter', sans-serif;
  background-color: #f8fafc;
}
""",
    "App.jsx": """import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';
import Navbar from './components/Navbar';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-slate-50 text-slate-900">
        <Navbar />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
""",
    "components/Navbar.jsx": """import { Link } from 'react-router-dom';

const Navbar = () => {
  return (
    <nav className="bg-white shadow-sm border-b border-slate-200">
      <div className="container mx-auto px-4 py-4 flex justify-between items-center">
        <Link to="/" className="text-2xl font-bold text-indigo-600">LuxeCart</Link>
        <div className="space-x-6">
          <Link to="/" className="text-slate-600 hover:text-indigo-600 transition-colors">Home</Link>
          <Link to="/login" className="text-slate-600 hover:text-indigo-600 transition-colors">Login</Link>
          <Link to="/register" className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition-colors">Register</Link>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
""",
    "pages/Home.jsx": """import { useState, useEffect } from 'react';
import axios from 'axios';

const Home = () => {
  const [products, setProducts] = useState([
    { id: 1, name: 'Premium Wireless Headphones', price: 299.99, imageUrl: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80', category: 'Electronics' },
    { id: 2, name: 'Minimalist Watch', price: 199.50, imageUrl: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80', category: 'Accessories' },
    { id: 3, name: 'Smart Camera', price: 499.00, imageUrl: 'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500&q=80', category: 'Electronics' }
  ]);

  return (
    <div className="space-y-8 animate-fade-in">
      <div className="text-center space-y-4 py-12">
        <h1 className="text-5xl font-extrabold tracking-tight text-slate-900">
          Discover Premium <span className="text-indigo-600">Products</span>
        </h1>
        <p className="text-xl text-slate-500 max-w-2xl mx-auto">
          Elevate your lifestyle with our curated collection of high-quality items.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        {products.map(product => (
          <div key={product.id} className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden hover:shadow-xl hover:-translate-y-1 transition-all duration-300">
            <div className="h-64 overflow-hidden bg-slate-100">
              <img src={product.imageUrl} alt={product.name} className="w-full h-full object-cover" />
            </div>
            <div className="p-6 space-y-4">
              <div className="flex justify-between items-start">
                <div>
                  <p className="text-sm font-medium text-indigo-600 mb-1">{product.category}</p>
                  <h3 className="text-lg font-bold text-slate-900">{product.name}</h3>
                </div>
                <p className="text-xl font-bold text-slate-900">${product.price}</p>
              </div>
              <button className="w-full bg-slate-900 text-white py-3 rounded-xl font-medium hover:bg-indigo-600 transition-colors">
                Add to Cart
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Home;
""",
    "pages/Login.jsx": """import { useState } from 'react';
import { Link } from 'react-router-dom';

const Login = () => {
  return (
    <div className="max-w-md mx-auto mt-16 bg-white p-8 rounded-3xl shadow-xl border border-slate-100">
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-slate-900">Welcome Back</h2>
        <p className="text-slate-500 mt-2">Sign in to your account</p>
      </div>
      
      <form className="space-y-6">
        <div className="space-y-2">
          <label className="text-sm font-medium text-slate-700">Email Address</label>
          <input type="email" className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-indigo-600 focus:ring-2 focus:ring-indigo-100 transition-all outline-none" placeholder="you@example.com" />
        </div>
        
        <div className="space-y-2">
          <label className="text-sm font-medium text-slate-700">Password</label>
          <input type="password" className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-indigo-600 focus:ring-2 focus:ring-indigo-100 transition-all outline-none" placeholder="••••••••" />
        </div>
        
        <button type="submit" className="w-full bg-indigo-600 text-white py-3 rounded-xl font-medium hover:bg-indigo-700 hover:shadow-lg transition-all">
          Sign In
        </button>
      </form>
      
      <p className="text-center mt-6 text-slate-600">
        Don't have an account? <Link to="/register" className="text-indigo-600 font-medium hover:underline">Register</Link>
      </p>
    </div>
  );
};

export default Login;
""",
    "pages/Register.jsx": """import { useState } from 'react';
import { Link } from 'react-router-dom';

const Register = () => {
  return (
    <div className="max-w-md mx-auto mt-16 bg-white p-8 rounded-3xl shadow-xl border border-slate-100">
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-slate-900">Create Account</h2>
        <p className="text-slate-500 mt-2">Join us and start shopping</p>
      </div>
      
      <form className="space-y-6">
        <div className="space-y-2">
          <label className="text-sm font-medium text-slate-700">Full Name</label>
          <input type="text" className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-indigo-600 focus:ring-2 focus:ring-indigo-100 transition-all outline-none" placeholder="John Doe" />
        </div>

        <div className="space-y-2">
          <label className="text-sm font-medium text-slate-700">Email Address</label>
          <input type="email" className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-indigo-600 focus:ring-2 focus:ring-indigo-100 transition-all outline-none" placeholder="you@example.com" />
        </div>
        
        <div className="space-y-2">
          <label className="text-sm font-medium text-slate-700">Password</label>
          <input type="password" className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-indigo-600 focus:ring-2 focus:ring-indigo-100 transition-all outline-none" placeholder="••••••••" />
        </div>
        
        <button type="submit" className="w-full bg-indigo-600 text-white py-3 rounded-xl font-medium hover:bg-indigo-700 hover:shadow-lg transition-all">
          Create Account
        </button>
      </form>
      
      <p className="text-center mt-6 text-slate-600">
        Already have an account? <Link to="/login" className="text-indigo-600 font-medium hover:underline">Sign In</Link>
      </p>
    </div>
  );
};

export default Register;
"""
}

for name, content in files.items():
    with open(os.path.join(base_dir, name), "w") as f:
        f.write(content)

tailwind_config = """/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      animation: {
        'fade-in': 'fadeIn 0.5s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0', transform: 'translateY(10px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        }
      }
    },
  },
  plugins: [],
}
"""
with open("frontend/tailwind.config.js", "w") as f:
    f.write(tailwind_config)

print("Frontend pages created.")
