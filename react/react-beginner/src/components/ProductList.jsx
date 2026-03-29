function ProductList({ products, onAddToCart }) {
  return (
    <div className="card">
      <h2>Products</h2>

      <div className="product-list">
        {products.map(product => (
          <div key={product.id} className="product-item">
            <div>
              <h3>{product.name}</h3>
              <p>Rs {product.price}</p>
            </div>

            <button onClick={() => onAddToCart(product)}>Add to Cart</button>
          </div>
        ))}
      </div>
    </div>
  )
}

export default ProductList