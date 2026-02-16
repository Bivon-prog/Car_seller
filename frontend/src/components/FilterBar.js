/**
 * FilterBar Component - Filtering controls for car inventory.
 * Allows filtering by make and price range.
 */
import React, { useState } from 'react';

const FilterBar = ({ filters, onFilterChange, onReset }) => {
  const [localFilters, setLocalFilters] = useState(filters);

  /**
   * Handle input changes
   */
  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setLocalFilters((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  /**
   * Apply filters
   */
  const handleApply = (e) => {
    e.preventDefault();
    onFilterChange(localFilters);
  };

  /**
   * Reset filters
   */
  const handleReset = () => {
    const resetFilters = {
      make: '',
      price_min: '',
      price_max: '',
    };
    setLocalFilters(resetFilters);
    onReset();
  };

  // Common car makes for dropdown
  const carMakes = [
    'Toyota', 'Honda', 'Ford', 'Chevrolet', 'BMW', 'Mercedes-Benz',
    'Audi', 'Volkswagen', 'Nissan', 'Hyundai', 'Kia', 'Mazda',
    'Subaru', 'Lexus', 'Tesla', 'Porsche', 'Jeep', 'Ram'
  ];

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-8">
      <form onSubmit={handleApply}>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {/* Make Filter */}
          <div>
            <label htmlFor="make" className="block text-sm font-medium text-gray-700 mb-2">
              Make
            </label>
            <select
              id="make"
              name="make"
              value={localFilters.make}
              onChange={handleInputChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            >
              <option value="">All Makes</option>
              {carMakes.map((make) => (
                <option key={make} value={make}>
                  {make}
                </option>
              ))}
            </select>
          </div>

          {/* Min Price Filter */}
          <div>
            <label htmlFor="price_min" className="block text-sm font-medium text-gray-700 mb-2">
              Min Price
            </label>
            <input
              type="number"
              id="price_min"
              name="price_min"
              value={localFilters.price_min}
              onChange={handleInputChange}
              placeholder="$0"
              min="0"
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            />
          </div>

          {/* Max Price Filter */}
          <div>
            <label htmlFor="price_max" className="block text-sm font-medium text-gray-700 mb-2">
              Max Price
            </label>
            <input
              type="number"
              id="price_max"
              name="price_max"
              value={localFilters.price_max}
              onChange={handleInputChange}
              placeholder="Any"
              min="0"
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            />
          </div>

          {/* Action Buttons */}
          <div className="flex items-end gap-2">
            <button
              type="submit"
              className="flex-1 bg-primary hover:bg-blue-700 text-white font-bold py-2 px-4 rounded transition-colors"
            >
              Apply
            </button>
            <button
              type="button"
              onClick={handleReset}
              className="flex-1 bg-gray-300 hover:bg-gray-400 text-gray-800 font-bold py-2 px-4 rounded transition-colors"
            >
              Reset
            </button>
          </div>
        </div>
      </form>
    </div>
  );
};

export default FilterBar;
