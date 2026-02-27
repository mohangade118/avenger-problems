import React from 'react';
import './WordSearchGrid.css';

const WordSearchGrid = ({ response }) => {
  if (!response || !response.grid || !response.words) {
    return null;
  }

  // Color palette for different words
  const colors = [
    '#FFB6C1', // Light Pink
    '#FFD700', // Gold
    '#90EE90', // Light Green
    '#87CEEB', // Sky Blue
    '#DDA0DD', // Plum
    '#F0E68C', // Khaki
    '#FFB347', // Pastel Orange
    '#98D8C8', // Mint
    '#F7DC6F', // Light Yellow
    '#BB8FCE', // Light Purple
  ];

  const wordPositionsMap = {};
  const colorMap = {};

  // Map colors to words
  response.words.found.forEach((word, index) => {
    colorMap[word] = colors[index % colors.length];
  });

  // Create a map of [row][col] -> { word, color }
  Object.entries(response.words.positions).forEach(([word, positions]) => {
    positions.forEach(([row, col]) => {
      const key = `${row}-${col}`;
      if (!wordPositionsMap[key]) {
        wordPositionsMap[key] = [];
      }
      wordPositionsMap[key].push({ word, color: colorMap[word] });
    });
  });

  const rows = response.grid.rows;
  const cols = response.grid.columns;
  const gridData = response.grid.data;

  return (
    <div className="word-search-container">
      <div className="word-search-header">
        <h2>🔍 Word Search Grid - Avengers Edition</h2>
        <p>Found <span className="highlight-text">{response.words.total_found}</span> out of <span className="highlight-text">{response.words.total_searched}</span> words (<span className="highlight-text">{response.words.found_percentage.toFixed(1)}%</span>)</p>
      </div>

      <div className="grid-wrapper">
        <div
          className="word-grid"
          style={{
            gridTemplateColumns: `repeat(${cols}, 1fr)`,
          }}
        >
          {gridData.map((row, rowIndex) =>
            row.map((letter, colIndex) => {
              const key = `${rowIndex}-${colIndex}`;
              const cellData = wordPositionsMap[key] || [];
              const isHighlighted = cellData.length > 0;
              const bgColor = isHighlighted ? cellData[0].color : 'transparent';

              return (
                <div
                  key={key}
                  className={`grid-cell ${isHighlighted ? 'highlighted' : ''}`}
                  style={{ backgroundColor: bgColor }}
                  title={isHighlighted ? cellData.map(d => d.word).join(', ') : ''}
                >
                  <span className="cell-letter">{letter}</span>
                </div>
              );
            })
          )}
        </div>
      </div>

      <div className="legend-section">
        <h3>📋 Found Words</h3>
        <div className="legend">
          {response.words.found.map((word, index) => (
            <div key={word} className="legend-item">
              <div
                className="legend-color"
                style={{ backgroundColor: colors[index % colors.length] }}
              ></div>
              <span className="legend-word">{word}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="stats-section">
        <h3>📊 Statistics</h3>
        <div className="stats-grid">
          <div className="stat-item">
            <div className="stat-label">Found Words</div>
            <div className="stat-value">{response.words.total_found}</div>
          </div>
          <div className="stat-item">
            <div className="stat-label">Total Words</div>
            <div className="stat-value">{response.words.total_searched}</div>
          </div>
          <div className="stat-item">
            <div className="stat-label">Success Rate</div>
            <div className="stat-value">{response.words.found_percentage.toFixed(1)}%</div>
          </div>
          <div className="stat-item">
            <div className="stat-label">Grid Size</div>
            <div className="stat-value">{rows}×{cols}</div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default WordSearchGrid;

