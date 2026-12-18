import { useState, useEffect } from 'react';
import { Palette, Check } from 'lucide-react';

const themes = [
  {
    id: 'beige-minimal',
    name: '🎨 Beige Minimal',
    description: 'Clean industrial design (Default)',
    colors: ['#7a8450', '#a65a4a', '#c9a05f']
  },
  {
    id: 'cyberpunk',
    name: '🌆 Cyberpunk',
    description: 'Neon dark with cyan accents',
    colors: ['#00ffff', '#ff0055', '#00ff88']
  },
  {
    id: 'ocean',
    name: '🌊 Deep Ocean',
    description: 'Navy blue with teal depths',
    colors: ['#00bfff', '#00e676', '#ff4569']
  },
  {
    id: 'sunset',
    name: '🌅 Sunset',
    description: 'Warm orange to purple gradient',
    colors: ['#ff6b35', '#c44569', '#4ecdc4']
  },
  {
    id: 'matrix',
    name: '💚 Matrix',
    description: 'Black with neon green',
    colors: ['#00ff41', '#ff0040', '#ffff00']
  },
  {
    id: 'nord',
    name: '❄️ Nord Dark',
    description: 'Nordic ice blue minimal',
    colors: ['#88c0d0', '#a3be8c', '#bf616a']
  }
];

export default function ThemeSelector() {
  const [currentTheme, setCurrentTheme] = useState(
    localStorage.getItem('app-theme') || 'beige-minimal'
  );
  const [isOpen, setIsOpen] = useState(false);

  useEffect(() => {
    // Remove all theme stylesheets
    document.querySelectorAll('link[data-theme]').forEach(link => link.remove());

    // Add selected theme
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = `/src/themes/${currentTheme}-theme.css`;
    link.setAttribute('data-theme', currentTheme);
    document.head.appendChild(link);

    localStorage.setItem('app-theme', currentTheme);
  }, [currentTheme]);

  return (
    <div className="theme-selector">
      <button
        className="theme-toggle"
        onClick={() => setIsOpen(!isOpen)}
        title="Change Theme"
      >
        <Palette size={20} />
      </button>

      {isOpen && (
        <div className="theme-dropdown">
          <div className="theme-dropdown-header">
            <Palette size={16} />
            <span>Choose Theme</span>
          </div>
          {themes.map(theme => (
            <button
              key={theme.id}
              className={`theme-option ${currentTheme === theme.id ? 'active' : ''}`}
              onClick={() => {
                setCurrentTheme(theme.id);
                setIsOpen(false);
              }}
            >
              <div className="theme-info">
                <div className="theme-name">
                  {theme.name}
                  {currentTheme === theme.id && <Check size={16} />}
                </div>
                <div className="theme-description">{theme.description}</div>
              </div>
              <div className="theme-colors">
                {theme.colors.map((color, idx) => (
                  <div
                    key={idx}
                    className="theme-color"
                    style={{ background: color }}
                  />
                ))}
              </div>
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
