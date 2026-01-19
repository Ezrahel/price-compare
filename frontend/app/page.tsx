"use client";

import React, { useState } from 'react';
import SearchBar from '@/components/SearchBar';
import ProductCard from '@/components/ProductCard';
import ComparisonTable from '@/components/ComparisonTable';
import GlassCard from '@/components/GlassCard';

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

export default function Home() {
  const [query, setQuery] = useState('');
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid');

  const handleSearch = React.useCallback(async (searchQuery: string) => {
    setQuery(searchQuery);
    setLoading(true);
    setError(null);
    setProducts([]);

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const res = await fetch(`${apiUrl}/search?query=${searchQuery}`);
      if (!res.ok) {
        throw new Error('Failed to fetch results');
      }
      const data = await res.json();
      setProducts(data.results);

      if (data.failed_sources && data.failed_sources.length > 0) {
        setError(`Note: The following sources are currently unavailable: ${data.failed_sources.join(', ')}`);
      }
    } catch (err: any) {
      console.error(err);
      setError('An error occurred while fetching results. Please try again.');
    } finally {
      setLoading(false);
    }
  }, []);

  return (
    <main className="min-h-screen p-4 md:p-8 pb-24">
      <div className="max-w-7xl mx-auto space-y-12">
        {/* Header Section */}
        <div className="flex flex-col items-center justify-center pt-10 space-y-6 text-center">
          <h1 className="text-5xl md:text-7xl font-bold tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-white to-gray-400 text-glow">
            Price<span className="text-[#ff6600]">Compare</span>
          </h1>
          <p className="text-xl text-gray-400 max-w-2xl">
            Find the best deals across Amazon, Jumia, Jiji, and Slot with our intelligent price comparison engine.
          </p>

          <div className="w-full max-w-3xl pt-8 relative z-50">
            <SearchBar onSearch={handleSearch} isLoading={loading} />
          </div>
        </div>

        {/* Results Section */}
        {error && (
          <div className={`text-center p-4 rounded-xl border max-w-2xl mx-auto mb-6 ${error.startsWith('Note:') ? 'text-yellow-400 bg-yellow-400/10 border-yellow-400/20' : 'text-red-400 bg-red-400/10 border-red-400/20'}`}>
            {error}
          </div>
        )}

        {products.length > 0 && (
          <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-700">
            <div className="flex justify-between items-center px-4">
              <h2 className="text-2xl font-semibold text-white">
                Found {products.length} results for <span className="text-[#ff6600]">"{query}"</span>
              </h2>
              <div className="flex space-x-2 bg-white/5 p-1 rounded-lg backdrop-blur-sm">
                <button
                  onClick={() => setViewMode('grid')}
                  className={`p-2 rounded-md transition-all ${viewMode === 'grid' ? 'bg-[#ff6600] text-white shadow-lg' : 'text-gray-400 hover:text-white'}`}
                >
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z" />
                  </svg>
                </button>
                <button
                  onClick={() => setViewMode('list')}
                  className={`p-2 rounded-md transition-all ${viewMode === 'list' ? 'bg-[#ff6600] text-white shadow-lg' : 'text-gray-400 hover:text-white'}`}
                >
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
                  </svg>
                </button>
              </div>
            </div>

            {viewMode === 'grid' ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {products.map((product, idx) => (
                  <ProductCard key={idx} product={product} />
                ))}
              </div>
            ) : (
              <ComparisonTable products={products} />
            )}
          </div>
        )}

        {!loading && products.length === 0 && query && !error && (
          <GlassCard className="text-center py-12 max-w-2xl mx-auto">
            <p className="text-gray-400 text-lg">No products found for "{query}". Try a different search term.</p>
          </GlassCard>
        )}
      </div>
    </main>
  );
}
