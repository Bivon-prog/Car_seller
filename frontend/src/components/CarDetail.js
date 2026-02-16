/**
 * CarDetail Component - Vehicle Detail Page (VDP).
 * Displays full specifications for a single car.
 */
import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { carAPI } from '../services/api';
import { useCart } from '../context/CartContext';

const CarDetail = () => {
  const { vin } = useParams();
  const navigate = useNavigate();
  const { addToSaved, removeFromSaved, isSaved } = useCart();
  
  const [car, setCar] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  
  const saved = car ? isSaved(car.vin) : false;

  /**
   * Fetch car details by VIN
   */
  useEffect(() => {
    const fetchCarDetail = async () => {
      try {
        setLoading(true);
        setError(null);
        const data = await carAPI.getCarByVin(vin);
        setCar(data);
      } catch (err) {
        console.error('Failed to fetch car details:', err);
        setError(err.response?.data?.error || 'Failed to load car details.');
      } finally {
        setLoading(false);
      }
    };

    fetchCarDetail();
  }, [vin]);

  /**
   * Toggle save status
   */
  const handleSaveToggle = () => {
    if (saved) {
      removeFromSaved(car.vin);
    } else {
      addToSaved(car);
    }
  };

  /**
   * Format price with commas
   */
  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
    }).format(price);
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-b-4 border-primary"></div>
      </div>
    );
  }

  if (error || !car) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
          <p>{error || 'Car not found'}</p>
          <button
            onClick={() => navigate('/')}
            className="mt-4 bg-primary hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
          >
            Back to Inventory
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      {/* Back Button */}
      <button
        onClick={() => navigate('/')}
        className="mb-6 flex items-center text-primary hover:underline"
      >
        <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 19l-7-7 7-7" />
        </svg>
        Back to Inventory
      </button>

      <div className="bg-white rounded-lg shadow-lg overflow-hidden">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 p-8">
          {/* Car Image */}
          <div>
            <div className="relative h-96 bg-gray-200 rounded-lg overflow-hidden">
              {car.image_url ? (
                <img
                  src={car.image_url}
                  alt={`${car.year} ${car.make} ${car.model}`}
                  className="w-full h-full object-cover"
                  onError={(e) => {
                    e.target.src = 'https://via.placeholder.com/800x600?text=No+Image';
                  }}
                />
              ) : (
                <div className="flex items-center justify-center h-full text-gray-400">
                  <span className="text-2xl">No Image Available</span>
                </div>
              )}
            </div>
          </div>

          {/* Car Details */}
          <div>
            <h1 className="text-4xl font-bold text-gray-900 mb-2">
              {car.year} {car.make} {car.model}
            </h1>
            
            <p className="text-3xl font-bold text-primary mb-6">{formatPrice(car.price)}</p>

            {/* Save Button */}
            <button
              onClick={handleSaveToggle}
              className={`mb-6 flex items-center gap-2 px-6 py-3 rounded-lg font-semibold transition-colors ${
                saved
                  ? 'bg-red-500 hover:bg-red-600 text-white'
                  : 'bg-gray-200 hover:bg-gray-300 text-gray-800'
              }`}
            >
              <svg
                className={`w-6 h-6 ${saved ? 'fill-white' : 'fill-none'} stroke-current`}
                viewBox="0 0 24 24"
                strokeWidth="2"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"
                />
              </svg>
              {saved ? 'Saved' : 'Save Car'}
            </button>

            {/* Specifications */}
            <div className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Specifications</h2>
              
              <div className="grid grid-cols-2 gap-4">
                <div className="bg-gray-50 p-4 rounded">
                  <p className="text-sm text-gray-600">VIN</p>
                  <p className="font-semibold text-gray-900">{car.vin}</p>
                </div>
                
                <div className="bg-gray-50 p-4 rounded">
                  <p className="text-sm text-gray-600">Year</p>
                  <p className="font-semibold text-gray-900">{car.year}</p>
                </div>
                
                <div className="bg-gray-50 p-4 rounded">
                  <p className="text-sm text-gray-600">Mileage</p>
                  <p className="font-semibold text-gray-900">
                    {car.mileage ? `${car.mileage.toLocaleString()} miles` : 'N/A'}
                  </p>
                </div>
                
                <div className="bg-gray-50 p-4 rounded">
                  <p className="text-sm text-gray-600">Transmission</p>
                  <p className="font-semibold text-gray-900">{car.transmission || 'N/A'}</p>
                </div>
                
                <div className="bg-gray-50 p-4 rounded">
                  <p className="text-sm text-gray-600">Fuel Type</p>
                  <p className="font-semibold text-gray-900">{car.fuel_type || 'N/A'}</p>
                </div>
                
                <div className="bg-gray-50 p-4 rounded">
                  <p className="text-sm text-gray-600">Color</p>
                  <p className="font-semibold text-gray-900">{car.color || 'N/A'}</p>
                </div>
              </div>

              {/* Description */}
              {car.description && (
                <div className="mt-6">
                  <h3 className="text-xl font-bold text-gray-900 mb-2">Description</h3>
                  <p className="text-gray-700 leading-relaxed">{car.description}</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CarDetail;
