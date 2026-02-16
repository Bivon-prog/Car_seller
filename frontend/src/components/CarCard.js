/**
 * CarCard Component - Individual car card for grid display.
 * Shows car image, make, model, year, price, and save/cart functionality.
 */
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';

const CarCard = ({ car }) => {
  const navigate = useNavigate();
  const { addToSaved, removeFromSaved, isSaved, addToCart, removeFromCart, isInCart } = useCart();
  const saved = isSaved(car.vin);
  const inCart = isInCart(car.vin);

  /**
   * Navigate to vehicle detail page
   */
  const handleCardClick = () => {
    navigate(`/car/${car.vin}`);
  };

  /**
   * Toggle save status
   */
  const handleSaveToggle = (e) => {
    e.stopPropagation(); // Prevent card click
    if (saved) {
      removeFromSaved(car.vin);
    } else {
      addToSaved(car);
    }
  };

  /**
   * Toggle cart status
   */
  const handleCartToggle = (e) => {
    e.stopPropagation(); // Prevent card click
    if (inCart) {
      removeFromCart(car.vin);
    } else {
      addToCart(car);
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

  return (
    <div
      onClick={handleCardClick}
      className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow duration-300 cursor-pointer"
    >
      {/* Car Image */}
      <div className="relative h-48 bg-gray-200">
        {car.image_url ? (
          <img
            src={car.image_url}
            alt={`${car.year} ${car.make} ${car.model}`}
            className="w-full h-full object-cover"
            onError={(e) => {
              e.target.src = 'https://via.placeholder.com/400x300?text=No+Image';
            }}
          />
        ) : (
          <div className="flex items-center justify-center h-full text-gray-400">
            <span className="text-lg">No Image Available</span>
          </div>
        )}

        {/* Save Button */}
        <button
          onClick={handleSaveToggle}
          className="absolute top-2 right-2 bg-white rounded-full p-2 shadow-md hover:bg-gray-100 transition-colors"
          aria-label={saved ? 'Remove from saved' : 'Save car'}
        >
          <svg
            className={`w-6 h-6 ${saved ? 'fill-red-500' : 'fill-none'} stroke-current ${
              saved ? 'text-red-500' : 'text-gray-600'
            }`}
            viewBox="0 0 24 24"
            strokeWidth="2"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"
            />
          </svg>
        </button>
      </div>

      {/* Car Details */}
      <div className="p-4">
        {/* Title */}
        <h3 className="text-xl font-bold text-gray-900 mb-1">
          {car.year} {car.make} {car.model}
        </h3>

        {/* Price */}
        <p className="text-2xl font-bold text-primary mb-3">{formatPrice(car.price)}</p>

        {/* Specifications */}
        <div className="space-y-1 text-sm text-gray-600 mb-4">
          {car.mileage && (
            <p>
              <span className="font-semibold">Mileage:</span>{' '}
              {car.mileage.toLocaleString()} miles
            </p>
          )}
          {car.transmission && (
            <p>
              <span className="font-semibold">Transmission:</span> {car.transmission}
            </p>
          )}
          {car.fuel_type && (
            <p>
              <span className="font-semibold">Fuel:</span> {car.fuel_type}
            </p>
          )}
          {car.color && (
            <p>
              <span className="font-semibold">Color:</span> {car.color}
            </p>
          )}
        </div>

        {/* Action Buttons */}
        <div className="space-y-2">
          <button
            onClick={handleCartToggle}
            className={`w-full font-bold py-2 px-4 rounded transition-colors ${
              inCart
                ? 'bg-green-500 hover:bg-green-600 text-white'
                : 'bg-primary hover:bg-blue-700 text-white'
            }`}
          >
            {inCart ? '✓ In Cart' : 'Add to Cart'}
          </button>
          
          <button
            onClick={handleCardClick}
            className="w-full bg-gray-200 hover:bg-gray-300 text-gray-800 font-bold py-2 px-4 rounded transition-colors"
          >
            View Details
          </button>
        </div>
      </div>
    </div>
  );
};

export default CarCard;
