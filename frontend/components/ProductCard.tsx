import React from 'react';
import GlassCard from './GlassCard';

interface Product {
    name: string;
    price: number;
    currency: string;
    store_name: string;
    product_url: string;
    image_url: string | null;
    specifications: Record<string, string>;
    rating?: number | null;
}

interface ProductCardProps {
    product: Product;
}

const ProductCard: React.FC<ProductCardProps> = ({ product }) => {
    return (
        <GlassCard className="h-full flex flex-col hover:scale-[1.02] transition-transform duration-300">
            <div className="mb-4 relative aspect-square bg-white/5 rounded-xl overflow-hidden flex items-center justify-center p-4">
                {product.image_url ? (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img
                        src={product.image_url}
                        alt={product.name}
                        className="object-contain w-full h-full mix-blend-normal"
                    />
                ) : (
                    <div className="text-gray-500">No Image</div>
                )}
                <div className="absolute top-2 right-2 bg-black/60 backdrop-blur-md px-2 py-1 rounded-md text-xs font-bold text-[#ff6600] border border-white/10">
                    {product.store_name}
                </div>
            </div>

            <div className="flex-1 flex flex-col">
                <h3 className="text-lg font-semibold leading-tight mb-2 line-clamp-2 text-white/90">
                    {product.name}
                </h3>

                <div className="mt-auto pt-4 border-t border-white/10">
                    <div className="flex justify-between items-end mb-4">
                        <div className="flex flex-col">
                            <span className="text-xs text-gray-400">Price</span>
                            <span className="text-2xl font-bold text-[#ff6600]">
                                ₦{product.price.toLocaleString()}
                            </span>
                        </div>
                        {product.rating && (
                            <div className="flex items-center text-sm text-yellow-500 bg-yellow-500/10 px-2 py-1 rounded-full">
                                <span>★ {product.rating.toFixed(1)}</span>
                            </div>
                        )}
                    </div>

                    <a
                        href={product.product_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="block w-full text-center py-3 rounded-lg glass-button"
                    >
                        View on Store
                    </a>
                </div>
            </div>
        </GlassCard>
    );
};

export default ProductCard;
