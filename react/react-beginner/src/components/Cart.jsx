function Cart({
  cartItems,
  onIncreaseQuantity,
  onDecreaseQuantity,
  onRemoveFromCart,
  totalItems,
  totalPrice,
}) {
  return (
    <div className="card">
      <h2>Cart</h2>

      {cartItems.length === 0 ? (
        <p className="empty-message">Your cart is empty.</p>
      ) : (
        <>
          <div className="cart-list">
            {cartItems.map(item => (
              <div key={item.id} className="cart-item-box">
                <div>
                  <h3>{item.name}</h3>
                  <p>
                    Rs {item.price} x {item.quantity}
                  </p>
                </div>

                <div className="cart-actions">
                  <button onClick={() => onIncreaseQuantity(item.id)}>+</button>
                  <button onClick={() => onDecreaseQuantity(item.id)}>-</button>
                  <button onClick={() => onRemoveFromCart(item.id)}>
                    Remove
                  </button>
                </div>
              </div>
            ))}
          </div>

          <div className="cart-summary">
            <p>Total Items: {totalItems}</p>
            <p>Total Price: Rs {totalPrice}</p>
          </div>
        </>
      )}
    </div>
  )
}

export default Cart