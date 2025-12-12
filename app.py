import time, sys, random, os
from datetime import datetime
from collections import deque

# ============================================
# FITUR 1: ADAPTIVE PATTERN LEARNER
# ============================================

class AdaptivePatternLearner:
    def __init__(self):
        self.pattern_history = deque(maxlen=10)  # Simpan 10 pola terakhir
        self.performance_scores = {}  # Skor performa setiap pola
        self.learning_mode = True
        
    def calculate_performance(self, pattern_length, render_time):
        if render_time == 0:
            return 100
        return min(100, (pattern_length / render_time) * 10)
    
    def learn_pattern(self, pattern_length, render_time):
        score = self.calculate_performance(pattern_length, render_time)
        
        if pattern_length not in self.performance_scores:
            self.performance_scores[pattern_length] = []
        
        self.performance_scores[pattern_length].append(score)
        self.pattern_history.append((pattern_length, score))
    
    def predict_best_pattern(self):
        if not self.performance_scores:
            return 8
        
        avg_scores = {
            length: sum(scores) / len(scores)
            for length, scores in self.performance_scores.items()
        }
        return max(avg_scores, key=avg_scores.get)
    
    def get_learning_status(self):
        if len(self.pattern_history) < 5:
            return "🧠 LEARNING MODE: Collecting data..."
        else:
            best = self.predict_best_pattern()
            return f"🎯 OPTIMIZED: Best pattern length = {best}"

# ============================================
# FITUR 3: Auto-Pattern Archive 💾
# ============================================

def auto_archive(cycle, env_sync, learner):
    """Backup otomatis setiap 10 cycle ke file pattern_archive.txt"""
    if cycle % 10 != 0:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("pattern_archive.txt", "a") as f:

        f.write("\n" + "="*60 + "\n")
        f.write(f"[{timestamp}] Auto-Archive Cycle {cycle}\n")
        f.write("="*60 + "\n")

        # Write system conditions
        f.write(f"Battery Level : {env_sync.battery_level:.1f}%\n")
        f.write(f"CPU Load      : {env_sync.cpu_load:.1f}%\n")
        f.write(f"Network Active: {env_sync.network_active}\n\n")

        # Write pattern history
        f.write("Recent Pattern History (length, score):\n")
        for length, score in learner.pattern_history:
            f.write(f"  - Length {length} | Score {score:.2f}\n")

        # Write performance stats
        f.write("\nPerformance Scores Summary:\n")
        for length, scores in learner.performance_scores.items():
            avg = sum(scores) / len(scores)
            f.write(f"  Pattern {length}: Avg Score = {avg:.2f}\n")

        f.write("="*60 + "\n\n")

# ============================================
# FITUR 2: ENVIRONMENTAL SYNC SYSTEM
# ============================================

class EnvironmentalSync:
    def __init__(self):
        self.battery_level = 100
        self.cpu_load = 0
        self.network_active = False
        
    def simulate_system_state(self):
        self.battery_level = max(20, self.battery_level - random.uniform(0.5, 2))
        self.cpu_load = random.uniform(10, 90)
        self.network_active = random.choice([True, False])
    
    def get_adaptive_speed(self):
        if self.cpu_load > 70:
            return 0.2
        elif self.cpu_load > 40:
            return 0.1
        else:
            return 0.05
    
    def get_pattern_intensity(self):
        if self.battery_level > 80:
            return 1.0
        elif self.battery_level > 50:
            return 0.7
        else:
            return 0.5
    
    def get_pattern_style(self):
        return '█' if self.network_active else '-'
    
    def get_status_display(self):
        battery_bar = '█' * int(self.battery_level / 10)
        cpu_bar = '█' * int(self.cpu_load / 10)
        network_status = "🟢 ONLINE" if self.network_active else "🔴 OFFLINE"
        
        return f"""
╔══════════════════════════════════════╗
║  ENVIRONMENTAL SYNC STATUS           ║
╠══════════════════════════════════════╣
║  Battery: [{battery_bar:<10}] {self.battery_level:.1f}%  ║
║  CPU Load: [{cpu_bar:<10}] {self.cpu_load:.1f}%  ║
║  Network: {network_status}                  ║
╚══════════════════════════════════════╝
"""

# ============================================
# MAIN PROGRAM
# ============================================

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

learner = AdaptivePatternLearner()
env_sync = EnvironmentalSync()
cycle_count = 0

try:
    print("🚀 SPIKE ADVANCED - Adaptive & Environmental Automation")
    print("=" * 60)
    time.sleep(2)
    
    while True:
        cycle_count += 1
        
        env_sync.simulate_system_state()
        speed = env_sync.get_adaptive_speed()
        intensity = env_sync.get_pattern_intensity()
        style = env_sync.get_pattern_style()
        
        if cycle_count > 5:
            max_length = learner.predict_best_pattern()
        else:
            max_length = 8
        
        clear_screen()
        
        print(env_sync.get_status_display())
        print(f"🔄 Cycle: {cycle_count} | {learner.get_learning_status()}")
        print("=" * 60)
        print()
        
        start_time = time.time()

        for i in range(1, max_length + 1):
            pattern_length = int((i * i) * intensity)
            print(style * pattern_length)
            time.sleep(speed)
        
        for i in range(max_length - 1, 0, -1):
            pattern_length = int((i * i) * intensity)
            print(style * pattern_length)
            time.sleep(speed)
        
        render_time = time.time() - start_time
        learner.learn_pattern(max_length, render_time)

        # [ARCHIVE FEATURE] 🔥
        auto_archive(cycle_count, env_sync, learner)
        
        print(f"\n⚡ Render Time: {render_time:.3f}s | Speed: {speed:.2f}s/frame")
        time.sleep(1)
        
except KeyboardInterrupt:
    print(f"\n\n{'='*60}")
    print(f"📊 SESSION SUMMARY")
    print(f"{'='*60}")
    print(f"Total Cycles: {cycle_count}")
    print(f"Patterns Learned: {len(learner.performance_scores)}")
    if learner.performance_scores:
        print(f"Best Pattern Length: {learner.predict_best_pattern()}")
    print(f"Final Battery: {env_sync.battery_level:.1f}%")
    print(f"{'='*60}")
    sys.exit()
