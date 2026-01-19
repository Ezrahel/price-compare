import React from 'react';

interface Product {
    name: string;
    price: number;
    store_name: string;
    specifications: Record<string, string>;
    product_url: string;
}

interface ComparisonTableProps {
    products: Product[];
}

const ComparisonTable: React.FC<ComparisonTableProps> = ({ products }) => {
    if (products.length === 0) return null;

    return (
        <div className="overflow-x-auto glass-panel rounded-2xl">
            <table className="w-full text-left text-sm text-gray-300">
                <thead className="text-xs uppercase bg-white/5 text-gray-100">
                    <tr>
                        <th scope="col" className="px-6 py-4">Product Name</th>
                        <th scope="col" className="px-6 py-4">Store</th>
                        <th scope="col" className="px-6 py-4 text-right">Price</th>
                        <th scope="col" className="px-6 py-4 text-center">Action</th>
                    </tr>
                </thead>
                <tbody className="divide-y divide-white/10">
                    {products.map((product, index) => (
                        <tr key={index} className="hover:bg-white/5 transition-colors">
                            <td className="px-6 py-4 font-medium text-white line-clamp-1 max-w-[200px]">
                                {product.name}
                            </td>
                            <td className="px-6 py-4">{product.store_name}</td>
                            <td className="px-6 py-4 text-right font-bold text-[#ff6600]">
                                ₦{product.price.toLocaleString()}
                            </td>
                            <td className="px-6 py-4 text-center">
                                <a
                                    href={product.product_url}
                                    target="_blank"
                                    rel="noopener noreferrer"
                                    className="text-[#ff6600] hover:text-white hover:underline transition-colors"
                                >
                                    Visit
                                </a>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default ComparisonTable;
