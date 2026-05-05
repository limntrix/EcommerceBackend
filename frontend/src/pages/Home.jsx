import { useState, useEffect, useContext } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';
import { CartContext } from '../context/CartContext';
import { AuthContext } from '../context/AuthContext';

const Home = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const { addToCart } = useContext(CartContext);
  const { user } = useContext(AuthContext);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const response = await api.get('/api/products');
        setProducts(response.data);
      } catch (err) {
        setError('Failed to load products');
      } finally {
        setLoading(false);
      }
    };
    fetchProducts();
  }, []);

  const handleAddToCart = async (productId) => {
    if (!user) {
      navigate('/login');
      return;
    }
    try {
      await addToCart(productId, 1);
      alert('Product added to cart!');
    } catch (err) {
      alert('Failed to add product to cart');
    }
  };

  if (loading) return <div className="text-center py-12 text-slate-500">Loading products...</div>;
  if (error) return <div className="text-center py-12 text-red-500">{error}</div>;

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
          <div key={product.id} className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden hover:shadow-xl hover:-translate-y-1 transition-all duration-300 flex flex-col">
            <div className="h-64 overflow-hidden bg-slate-100 flex-shrink-0">
              {/* Fallback image if product doesn't have one */}
              <img src={product.imageUrl || 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80'} alt={product.name} className="w-full h-full object-cover" />
            </div>
            <div className="p-6 space-y-4 flex flex-col flex-grow">
              <div className="flex justify-between items-start mb-auto">
                <div>
                  <p className="text-sm font-medium text-indigo-600 mb-1">{product.category?.name || 'Category'}</p>
                  <h3 className="text-lg font-bold text-slate-900">{product.name}</h3>
                </div>
                <p className="text-xl font-bold text-slate-900">${product.price}</p>
              </div>
              <p className="text-sm text-slate-500 line-clamp-2">{product.description}</p>
              <button 
                onClick={() => handleAddToCart(product.id)}
                className="w-full bg-slate-900 text-white py-3 rounded-xl font-medium hover:bg-indigo-600 transition-colors mt-4"
              >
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
