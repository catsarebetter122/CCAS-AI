// Matrix digital rain effect for background
class MatrixRain {
    constructor() {
        this.canvas = null;
        this.ctx = null;
        this.characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%^&*()_+-=[]{}|;:,.<>?";
        this.drops = [];
        this.fontSize = 14;
        this.columns = 0;
        this.animationId = null;
    }

    init() {
        // Create canvas for matrix effect
        this.canvas = document.createElement('canvas');
        this.canvas.className = 'matrix-bg';
        document.body.appendChild(this.canvas);
        
        this.ctx = this.canvas.getContext('2d');
        
        // Set canvas size
        this.resizeCanvas();
        
        // Initialize drops
        this.initDrops();
        
        // Start animation
        this.animate();
        
        // Handle window resize
        window.addEventListener('resize', () => this.resizeCanvas());
    }

    resizeCanvas() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
        this.columns = Math.floor(this.canvas.width / this.fontSize);
        this.initDrops();
    }

    initDrops() {
        this.drops = [];
        for (let i = 0; i < this.columns; i++) {
            this.drops[i] = Math.random() * this.canvas.height;
        }
    }

    animate() {
        // Clear canvas with fade effect
        this.ctx.fillStyle = 'rgba(0, 0, 0, 0.05)';
        this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
        
        // Set text style
        this.ctx.fillStyle = '#00FF41';
        this.ctx.font = `${this.fontSize}px Courier New`;
        
        // Draw characters
        for (let i = 0; i < this.drops.length; i++) {
            const character = this.characters[Math.floor(Math.random() * this.characters.length)];
            this.ctx.fillText(character, i * this.fontSize, this.drops[i]);
            
            // Reset drop when it reaches bottom
            if (this.drops[i] > this.canvas.height && Math.random() > 0.975) {
                this.drops[i] = 0;
            }
            
            // Move drop down
            this.drops[i] += this.fontSize;
        }
        
        this.animationId = requestAnimationFrame(() => this.animate());
    }

    destroy() {
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
        if (this.canvas && this.canvas.parentNode) {
            this.canvas.parentNode.removeChild(this.canvas);
        }
    }
}

// Matrix text typing effect
class MatrixTyping {
    constructor(element, text, speed = 50) {
        this.element = element;
        this.text = text;
        this.speed = speed;
        this.index = 0;
        this.isTyping = false;
    }

    start() {
        if (this.isTyping) return;
        
        this.isTyping = true;
        this.element.textContent = '';
        this.type();
    }

    type() {
        if (this.index < this.text.length) {
            // Add random characters briefly before correct character
            if (Math.random() > 0.7) {
                const randomChar = String.fromCharCode(33 + Math.floor(Math.random() * 94));
                this.element.textContent = this.text.substring(0, this.index) + randomChar;
                setTimeout(() => {
                    this.element.textContent = this.text.substring(0, this.index + 1);
                    this.index++;
                    setTimeout(() => this.type(), this.speed);
                }, 20);
            } else {
                this.element.textContent = this.text.substring(0, this.index + 1);
                this.index++;
                setTimeout(() => this.type(), this.speed);
            }
        } else {
            this.isTyping = false;
        }
    }
}

// Matrix glitch effect for errors
function applyMatrixGlitch(element, duration = 1000) {
    element.classList.add('matrix-glitch');
    setTimeout(() => {
        element.classList.remove('matrix-glitch');
    }, duration);
}

// Matrix loading effect
function showMatrixLoading(container) {
    const loadingDiv = document.createElement('div');
    loadingDiv.className = 'layout-loading';
    loadingDiv.innerHTML = `
        <div class="matrix-spinner"></div>
        <span style="margin-left: 1rem;">ACCESSING MAINFRAME...</span>
    `;
    container.appendChild(loadingDiv);
    return loadingDiv;
}

function hideMatrixLoading(loadingElement) {
    if (loadingElement && loadingElement.parentNode) {
        loadingElement.parentNode.removeChild(loadingElement);
    }
}

// Initialize matrix effects when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Start matrix rain effect
    const matrixRain = new MatrixRain();
    matrixRain.init();
    
    // Apply typing effect to titles
    const titles = document.querySelectorAll('.matrix-title');
    titles.forEach(title => {
        const originalText = title.textContent;
        const typing = new MatrixTyping(title, originalText);
        typing.start();
    });
    
    // Add matrix glow effect to interactive elements
    const interactiveElements = document.querySelectorAll('.matrix-btn, .campus-nav-link, .channel-item');
    interactiveElements.forEach(element => {
        element.addEventListener('mouseenter', function() {
            this.style.boxShadow = '0 0 15px rgba(0, 255, 65, 0.8)';
        });
        
        element.addEventListener('mouseleave', function() {
            this.style.boxShadow = '';
        });
    });
    
    // Store matrix rain instance globally for cleanup
    window.matrixRain = matrixRain;
});

// Cleanup on page unload
window.addEventListener('beforeunload', function() {
    if (window.matrixRain) {
        window.matrixRain.destroy();
    }
});
