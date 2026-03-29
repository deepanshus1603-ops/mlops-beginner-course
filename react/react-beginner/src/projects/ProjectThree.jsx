import { useMemo, useState } from 'react'
import ProductList from '../components/ProductList'
import Cart from '../components/Cart'

function ProjectThree() {
  const products = [
    { id: 1, name: 'T-Shirt', price: 499 },
    { id: 2, name: 'Shoes', price: 1499 },
    { id: 3, name: 'Cap', price: 299 },
    { id: 4, name: 'Watch', price: 1999 },
  ]

  const [cartItems, setCartItems] = useState([])

  function addToCart(product) {
    setCartItems(prevCartItems => {
      const existingItem = prevCartItems.find(item => item.id === product.id)

      if (existingItem) {
        return prevCartItems.map(item =>
          item.id === product.id
            ? { ...item, quantity: item.quantity + 1 }
            : item
        )
      }

      return [...prevCartItems, { ...product, quantity: 1 }]
    })
  }

  function increaseQuantity(id) {
    setCartItems(prevCartItems =>
      prevCartItems.map(item =>
        item.id === id ? { ...item, quantity: item.quantity + 1 } : item
      )
    )
  }

  function decreaseQuantity(id) {
    setCartItems(prevCartItems =>
      prevCartItems
        .map(item =>
          item.id === id ? { ...item, quantity: item.quantity - 1 } : item
        )
        .filter(item => item.quantity > 0)
    )
  }

  function removeFromCart(id) {
    setCartItems(prevCartItems =>
      prevCartItems.filter(item => item.id !== id)
    )
  }

  const totalItems = useMemo(() => {
    return cartItems.reduce((sum, item) => sum + item.quantity, 0)
  }, [cartItems])

  const totalPrice = useMemo(() => {
    return cartItems.reduce((sum, item) => sum + item.price * item.quantity, 0)
  }, [cartItems])

  return (
    <div className="project-card">
      <h2>Project 3 - Shopping Cart</h2>

      <div className="shopping-layout">
        <ProductList products={products} onAddToCart={addToCart} />

        <Cart
          cartItems={cartItems}
          onIncreaseQuantity={increaseQuantity}
          onDecreaseQuantity={decreaseQuantity}
          onRemoveFromCart={removeFromCart}
          totalItems={totalItems}
          totalPrice={totalPrice}
        />
      </div>
    </div>
  )
}

export default ProjectThree