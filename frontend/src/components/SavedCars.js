/**
 * SavedCars Component - Display user's saved/favorited cars.
 */
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import CarCard from './CarCard';

const SavedCars = () => {
  const navigate = useNavigate();
  const { savedCars, clearSaved } = useCart();

  if (savedCars.length === 0) {
    return (
      <div className="container mx-auto px-4 py-8">
        <h1 className="text-4xl font-bold text-gray-900 mb-8">Saved Cars</h1>
        <div className="text-center py-12">
          <svg
            className="mx-auto h-24 w-24 text-gray-400 mb-4"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth="2"
              d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"
            />
          </svg>
          <p className="text-xl text-gray-600 mb-4">No saved cars yet</p>
          <button
            onClick={() => navigate('/')}
            className="bg-primary hover:bg-blue-700 text-white font-bold py-2 px-6 rounded"
          >
            Browse Inventory
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Saved Cars</h1>
          <p className="text-gray-600">
            You have {savedCars.length} saved {savedCars.length === 1 ? 'car' : 'cars'}
          </p>
        </div>
        <button
          onClick={clearSaved}
          className="bg-red-500 hover:bg-red-600 text-white font-bold py-2 px-4 rounded"
        >
          Clear All
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        {savedCars.map((car) => (
          <CarCard key={car.vin} car={car} />
        ))}
      </div>
    </div>
  );
};

export default SavedCars;
