/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        reddit: {
          orange: '#FF4500',
          blue: '#0079D3',
        },
        brand: {
          primary: '#3B82F6',
          secondary: '#8B5CF6',
          accent: '#F59E0B',
        }
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
  ],
} 