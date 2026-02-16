/**
 * CarList Component - Main inventory grid displaying car cards.
 * Fetches data from Django API and renders with Tailwind CSS styling.
 */
import React, { useState, useEffect } from 'react';
import { carAPI } from '../services/api';
import CarCard from './CarCard';
import FilterBar from './FilterBar';

const CarList = () => {
  const [cars, setCars] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({
    make: '',
    price_min: '',
    price_max: '',
  });

  /**
   * Fetch cars from API with current filters
   */
  const fetchCars = async () => {
    try {
      setLoading(true);
      setError(null);

      // Build query params, excluding empty values
      const params = {};
      if (filters.make) params.make = filters.make;
      if (filters.price_min) params.price_min = filters.price_min;
      if (filters.price_max) params.price_max = filters.price_max;

      const data = await carAPI.getCars(params);
      setCars(data);
    } catch (err) {
      console.error('Failed to fetch cars:', err);
      setError(err.response?.data?.error || 'Failed to load cars. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // Fetch cars on component mount and when filters change
  useEffect(() => {
    fetchCars();
  }, [filters]);

  /**
   * Handle filter changes from FilterBar
   */
  const handleFilterChange = (newFilters) => {
    setFilters(newFilters);
  };

  /**
   * Handle filter reset
   */
  const handleFilterReset = () => {
    setFilters({
      make: '',
      price_min: '',
      price_max: '',
    });
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-b-4 border-primary"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
          <strong className="font-bold">Error: </strong>
          <span className="block sm:inline">{error}</span>
          <button
            onClick={fetchCars}
            className="mt-4 bg-red-500 hover:bg-red-600 text-white font-bold py-2 px-4 rounded"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-gray-900 mb-2">Car Inventory</h1>
        <p className="text-gray-600">Browse our selection of quality vehicles</p>
      </div>

      {/* Filter Bar */}
      <FilterBar
        filters={filters}
        onFilterChange={handleFilterChange}
        onReset={handleFilterReset}
      />

      {/* Results Count */}
      <div className="mb-6">
        <p className="text-gray-700">
          Showing <span className="font-semibold">{cars.length}</span> vehicles
        </p>
      </div>

      {/* Car Grid */}
      {cars.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-xl text-gray-600">No cars found matching your criteria.</p>
          <button
            onClick={handleFilterReset}
            className="mt-4 text-primary hover:underline"
          >
            Clear filters
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {cars.map((car) => (
            <CarCard key={car.vin} car={car} />
          ))}
        </div>
      )}
    </div>
  );
};

export default CarList;
