// ========== LARGE GLOWING DNA STRANDS (Purple & Blue) ==========
const canvas = document.getElementById('dnaCanvas');
if (canvas) {
    const ctx = canvas.getContext('2d');
    let width, height;
    let time = 0;
    let glowEnabled = true;

    function resizeCanvas() {
        width = window.innerWidth;
        height = window.innerHeight;
        canvas.width = width;
        canvas.height = height;
    }
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    // DNA parameters (large scale)
    const segments = 70;          // smooth helix
    const amplitude = 85;         // wide waves
    const wavelength = 0.014;
    const speed = 0.0016;
    const nodeRadius = 5;

    function drawDNA() {
        if (!ctx) return;
        ctx.clearRect(0, 0, width, height);
        
        const centerX = width / 2;
        const centerY = height / 2;
        const maxHeight = Math.min(height * 0.85, 650);
        const startY = centerY - maxHeight/2;
        const stepY = maxHeight / segments;
        
        const colorLeft = `rgba(156, 39, 176, ${glowEnabled ? 0.85 : 0.55})`;
        const colorRight = `rgba(30, 136, 229, ${glowEnabled ? 0.85 : 0.55})`;
        
        let pointsLeft = [];
        let pointsRight = [];
        
        for (let i = 0; i <= segments; i++) {
            const y = startY + i * stepY;
            const phase = i * wavelength + time;
            const xOffset = amplitude * Math.sin(phase);
            const xLeft = centerX - 80 + xOffset;
            const xRight = centerX + 80 - xOffset;
            pointsLeft.push({x: xLeft, y});
            pointsRight.push({x: xRight, y});
        }
        
        // Draw left strand
        ctx.beginPath();
        ctx.moveTo(pointsLeft[0].x, pointsLeft[0].y);
        for (let i = 1; i < pointsLeft.length; i++) ctx.lineTo(pointsLeft[i].x, pointsLeft[i].y);
        ctx.strokeStyle = colorLeft;
        ctx.lineWidth = 4.5;
        ctx.shadowBlur = glowEnabled ? 16 : 0;
        ctx.shadowColor = '#9C27B0';
        ctx.stroke();
        
        // Draw right strand
        ctx.beginPath();
        ctx.moveTo(pointsRight[0].x, pointsRight[0].y);
        for (let i = 1; i < pointsRight.length; i++) ctx.lineTo(pointsRight[i].x, pointsRight[i].y);
        ctx.strokeStyle = colorRight;
        ctx.shadowBlur = glowEnabled ? 16 : 0;
        ctx.shadowColor = '#1E88E5';
        ctx.stroke();
        
        // Nodes
        for (let i = 0; i < pointsLeft.length; i+=2) {
            ctx.beginPath();
            ctx.arc(pointsLeft[i].x, pointsLeft[i].y, nodeRadius, 0, Math.PI*2);
            ctx.fillStyle = '#CE93D8';
            ctx.shadowBlur = 12;
            ctx.fill();
            
            ctx.beginPath();
            ctx.arc(pointsRight[i].x, pointsRight[i].y, nodeRadius, 0, Math.PI*2);
            ctx.fillStyle = '#64B5F6';
            ctx.fill();
        }
        
        // Rungs
        for (let i = 0; i < pointsLeft.length; i+=2) {
            ctx.beginPath();
            ctx.moveTo(pointsLeft[i].x, pointsLeft[i].y);
            ctx.lineTo(pointsRight[i].x, pointsRight[i].y);
            ctx.strokeStyle = `rgba(200, 180, 255, ${glowEnabled ? 0.65 : 0.4})`;
            ctx.lineWidth = 2.5;
            ctx.shadowBlur = 6;
            ctx.stroke();
        }
        
        // Floating sparkles
        for (let i = 0; i < 100; i++) {
            const x = (Math.sin(time * 0.6 + i) * 0.6 + 0.5) * width;
            const y = (Math.cos(time * 0.4 + i * 1.3) * 0.5 + 0.5) * height;
            const size = 1.8 + Math.sin(time * 2.5 + i) * 0.8;
            const sparkColor = i % 2 === 0 ? '#CE93D8' : '#64B5F6';
            ctx.beginPath();
            ctx.arc(x, y, size, 0, Math.PI*2);
            ctx.fillStyle = sparkColor;
            ctx.shadowBlur = 10;
            ctx.fill();
        }
        
        time += speed;
        requestAnimationFrame(drawDNA);
    }
    
    drawDNA();

    // Glow toggle
    const glowToggle = document.getElementById('glowToggle');
    if (glowToggle) {
        glowToggle.addEventListener('click', () => {
            glowEnabled = !glowEnabled;
            const icon = glowToggle.querySelector('i');
            if (glowEnabled) {
                icon.classList.remove('fa-star-of-life');
                icon.classList.add('fa-gem');
                document.documentElement.style.setProperty('--glow-purple', '0 0 18px #9C27B0');
                document.documentElement.style.setProperty('--glow-blue', '0 0 18px #1E88E5');
            } else {
                icon.classList.remove('fa-gem');
                icon.classList.add('fa-star-of-life');
                document.documentElement.style.setProperty('--glow-purple', '0 0 4px #9C27B0');
                document.documentElement.style.setProperty('--glow-blue', '0 0 4px #1E88E5');
            }
        });
    }
}

// Additional dark mode toggle if needed (kept for compatibility)
const themeToggle = document.getElementById('themeToggle');
if (themeToggle) {
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark');
        const icon = themeToggle.querySelector('i');
        if (document.body.classList.contains('dark')) {
            icon.classList.remove('fa-moon');
            icon.classList.add('fa-sun');
        } else {
            icon.classList.remove('fa-sun');
            icon.classList.add('fa-moon');
        }
    });
}