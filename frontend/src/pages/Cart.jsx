import { useContext } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { CartContext } from '../context/CartContext';

const Cart = () => {
  const { cartItems, removeFromCart, updateQuantity } = useContext(CartContext);
  const navigate = useNavigate();

  const total = cartItems.reduce((sum, item) => sum + (item.product.price * item.quantity), 0);

  if (cartItems.length === 0) {
    return (
      <div className="text-center py-20 animate-fade-in">
        <h2 className="text-3xl font-bold text-slate-900 mb-4">Your cart is empty</h2>
        <p className="text-slate-500 mb-8">Looks like you haven't added anything yet.</p>
        <Link to="/" className="bg-indigo-600 text-white px-8 py-3 rounded-xl font-medium hover:bg-indigo-700 transition-colors">
          Start Shopping
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto animate-fade-in">
      <h1 className="text-3xl font-bold text-slate-900 mb-8">Shopping Cart</h1>
      
      <div className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
        <div className="p-6 divide-y divide-slate-100">
          {cartItems.map(item => (
            <div key={item.id} className="py-6 flex flex-col md:flex-row items-center gap-6 first:pt-0 last:pb-0">
              <div className="w-24 h-24 bg-slate-100 rounded-xl overflow-hidden flex-shrink-0">
                <img src={item.product.imageUrl || 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80'} alt={item.product.name} className="w-full h-full object-cover" />
              </div>
              
              <div className="flex-grow text-center md:text-left">
                <h3 className="text-lg font-bold text-slate-900">{item.product.name}</h3>
                <p className="text-indigo-600 font-medium">${item.product.price}</p>
              </div>
              
              <div className="flex items-center gap-4">
                <div className="flex items-center border border-slate-200 rounded-lg overflow-hidden">
                  <button 
                    onClick={() => updateQuantity(item.id, Math.max(1, item.quantity - 1))}
                    className="px-3 py-1 bg-slate-50 hover:bg-slate-100 text-slate-600 font-medium transition-colors"
                  >-</button>
                  <span className="px-4 font-medium text-slate-900">{item.quantity}</span>
                  <button 
                    onClick={() => updateQuantity(item.id, item.quantity + 1)}
                    className="px-3 py-1 bg-slate-50 hover:bg-slate-100 text-slate-600 font-medium transition-colors"
                  >+</button>
                </div>
                
                <button 
                  onClick={() => removeFromCart(item.id)}
                  className="text-red-500 hover:text-red-700 font-medium p-2"
                >
                  Remove
                </button>
              </div>
            </div>
          ))}
        </div>
        
        <div className="bg-slate-50 p-6 border-t border-slate-100 flex flex-col md:flex-row justify-between items-center gap-6">
          <div className="text-center md:text-left">
            <p className="text-slate-500 mb-1">Total Amount</p>
            <p className="text-3xl font-bold text-slate-900">${total.toFixed(2)}</p>
          </div>
          
          <button 
            onClick={() => navigate('/checkout')}
            className="w-full md:w-auto bg-slate-900 text-white px-8 py-3 rounded-xl font-medium hover:bg-indigo-600 transition-colors"
          >
            Proceed to Checkout
          </button>
        </div>
      </div>
    </div>
  );
};

export default Cart;
