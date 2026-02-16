/**
 * Shopping Cart Context for managing cart items.
 * Uses React Context API for global state management.
 */
import React, { createContext, useContext, useState, useEffect } from 'react';

const CartContext = createContext();

export const useCart = () => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart must be used within a CartProvider');
  }
  return context;
};

export const CartProvider = ({ children }) => {
  const [cartItems, setCartItems] = useState([]);
  const [savedCars, setSavedCars] = useState([]);

  // Load cart and saved cars from localStorage on mount
  useEffect(() => {
    const storedCart = localStorage.getItem('cartItems');
    const storedSaved = localStorage.getItem('savedCars');
    
    if (storedCart) {
      try {
        setCartItems(JSON.parse(storedCart));
      } catch (error) {
        console.error('Error loading cart:', error);
      }
    }
    
    if (storedSaved) {
      try {
        setSavedCars(JSON.parse(storedSaved));
      } catch (error) {
        console.error('Error loading saved cars:', error);
      }
    }
  }, []);

  // Persist cart to localStorage
  useEffect(() => {
    localStorage.setItem('cartItems', JSON.stringify(cartItems));
  }, [cartItems]);

  // Persist saved cars to localStorage
  useEffect(() => {
    localStorage.setItem('savedCars', JSON.stringify(savedCars));
  }, [savedCars]);

  /**
   * Add a car to shopping cart
   * @param {Object} car - Car object to add
   */
  const addToCart = (car) => {
    setCartItems((prev) => {
      // Prevent duplicates
      if (prev.some((c) => c.vin === car.vin)) {
        return prev;
      }
      return [...prev, car];
    });
  };

  /**
   * Remove a car from shopping cart
   * @param {string} vin - Vehicle Identification Number
   */
  const removeFromCart = (vin) => {
    setCartItems((prev) => prev.filter((car) => car.vin !== vin));
  };

  /**
   * Check if a car is in cart
   * @param {string} vin - Vehicle Identification Number
   * @returns {boolean}
   */
  const isInCart = (vin) => {
    return cartItems.some((car) => car.vin === vin);
  };

  /**
   * Clear all items from cart
   */
  const clearCart = () => {
    setCartItems([]);
  };

  /**
   * Calculate total cart value
   * @returns {number}
   */
  const getCartTotal = () => {
    return cartItems.reduce((total, car) => total + parseFloat(car.price), 0);
  };

  /**
   * Add a car to saved list
   * @param {Object} car - Car object to save
   */
  const addToSaved = (car) => {
    setSavedCars((prev) => {
      // Prevent duplicates
      if (prev.some((c) => c.vin === car.vin)) {
        return prev;
      }
      return [...prev, car];
    });
  };

  /**
   * Remove a car from saved list
   * @param {string} vin - Vehicle Identification Number
   */
  const removeFromSaved = (vin) => {
    setSavedCars((prev) => prev.filter((car) => car.vin !== vin));
  };

  /**
   * Check if a car is saved
   * @param {string} vin - Vehicle Identification Number
   * @returns {boolean}
   */
  const isSaved = (vin) => {
    return savedCars.some((car) => car.vin === vin);
  };

  /**
   * Clear all saved cars
   */
  const clearSaved = () => {
    setSavedCars([]);
  };

  const value = {
    // Cart
    cartItems,
    addToCart,
    removeFromCart,
    isInCart,
    clearCart,
    getCartTotal,
    cartCount: cartItems.length,
    
    // Saved cars
    savedCars,
    addToSaved,
    removeFromSaved,
    isSaved,
    clearSaved,
    savedCount: savedCars.length,
  };

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>;
};
