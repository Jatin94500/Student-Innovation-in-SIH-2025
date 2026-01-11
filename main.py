import sys
import random
import math
from datetime import datetime
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QTimer, QRect, QPoint
from PyQt5.QtGui import QFont, QPainter, QColor, QPen, QBrush, QLinearGradient, QPolygon, QRadialGradient

class TelemetryWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setFixedSize(280, 180)
        self.altitude = 125.5
        self.velocity = 3.2
        self.heading = 245
        self.pitch = 2.5
        self.roll = -1.2
        self.yaw = 0.8
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), QColor(8, 12, 8))
        
        # Title
        painter.setPen(QColor(255, 170, 0))
        painter.setFont(QFont("Consolas", 9, QFont.Bold))
        painter.drawText(5, 15, "TELEMETRY DATA")
        
        # Draw data
        painter.setPen(QColor(0, 255, 100))
        painter.setFont(QFont("Consolas", 8))
        y = 35
        data = [
            f"ALTITUDE:  {self.altitude:.1f} m",
            f"VELOCITY:  {self.velocity:.2f} m/s",
            f"HEADING:   {self.heading}°",
            f"PITCH:     {self.pitch:+.1f}°",
            f"ROLL:      {self.roll:+.1f}°",
            f"YAW:       {self.yaw:+.1f}°"
        ]
        for line in data:
            painter.drawText(10, y, line)
            y += 20

class MeteorologicalWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setFixedSize(280, 120)
        self.temperature = 22.5
        self.humidity = 65
        self.wind_speed = 12.3
        self.pressure = 1013
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), QColor(10, 15, 10))
        
        # Draw meteorological data
        painter.setPen(QColor(0, 255, 100))
        painter.setFont(QFont("Consolas", 8))
        y = 20
        data = [
            f"TEMP:      {self.temperature:.1f}°C",
            f"HUMIDITY:  {self.humidity}%",
            f"WIND:      {self.wind_speed:.1f} km/h",
            f"PRESSURE:  {self.pressure} hPa"
        ]
        for line in data:
            painter.drawText(10, y, line)
            y += 25

class RadarWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setMinimumSize(300, 300)
        self.angle = 0
        self.obstacles = [(150, 120), (200, 180), (100, 200)]
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Background
        painter.fillRect(self.rect(), QColor(10, 15, 10))
        
        center_x = self.width() // 2
        center_y = self.height() // 2
        
        # Draw radar circles
        painter.setPen(QPen(QColor(0, 255, 100, 50), 1))
        for i in range(1, 5):
            radius = i * 50
            painter.drawEllipse(center_x-radius, center_y-radius, radius*2, radius*2)
        
        # Draw crosshair
        painter.drawLine(center_x, 0, center_x, self.height())
        painter.drawLine(0, center_y, self.width(), center_y)
        
        # Draw scanning line
        painter.setPen(QPen(QColor(0, 255, 100, 150), 2))
        import math
        end_x = center_x + int(200 * math.cos(math.radians(self.angle)))
        end_y = center_y + int(200 * math.sin(math.radians(self.angle)))
        painter.drawLine(center_x, center_y, end_x, end_y)
        
        # Draw obstacles
        painter.setBrush(QColor(255, 100, 0, 200))
        painter.setPen(QPen(QColor(255, 150, 0), 2))
        for ox, oy in self.obstacles:
            painter.drawEllipse(ox-5, oy-5, 10, 10)
        
        # Draw drone position
        painter.setBrush(QColor(0, 255, 100))
        painter.drawEllipse(center_x-8, center_y-8, 16, 16)

class TerrainMapWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setMinimumSize(600, 300)
        self.drone_x = 300
        self.drone_y = 150
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Background
        painter.fillRect(self.rect(), QColor(8, 12, 8))
        
        # Draw grid
        painter.setPen(QPen(QColor(0, 255, 100, 30), 1))
        for x in range(0, self.width(), 30):
            painter.drawLine(x, 0, x, self.height())
        for y in range(0, self.height(), 30):
            painter.drawLine(0, y, self.width(), y)
        
        # Draw terrain contours
        painter.setPen(QPen(QColor(0, 255, 100, 80), 2))
        import random
        random.seed(42)
        for i in range(10):
            points = []
            for j in range(20):
                x = j * 30 + random.randint(-10, 10)
                y = 50 + i * 25 + random.randint(-15, 15)
                points.append((x, y))
            for k in range(len(points)-1):
                painter.drawLine(points[k][0], points[k][1], points[k+1][0], points[k+1][1])
        
        # Draw drone
        painter.setBrush(QColor(255, 100, 0))
        painter.setPen(QPen(QColor(255, 150, 0), 2))
        painter.drawEllipse(self.drone_x-10, self.drone_y-10, 20, 20)
        
        # Draw drone trail
        painter.setPen(QPen(QColor(255, 100, 0, 100), 1))
        for i in range(5):
            painter.drawEllipse(self.drone_x-50*i-5, self.drone_y-5, 10, 10)

class CameraFeedWidget(QFrame):
    def __init__(self, cam_id):
        super().__init__()
        self.cam_id = cam_id
        self.setFixedSize(140, 100)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        
        # Simulate camera feed with gradient
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        gradient.setColorAt(0, QColor(40, 30, 20))
        gradient.setColorAt(1, QColor(60, 50, 40))
        painter.fillRect(self.rect(), gradient)
        
        # Add noise effect
        import random
        painter.setPen(QColor(80, 70, 60, 50))
        for _ in range(100):
            x = random.randint(0, self.width())
            y = random.randint(0, self.height())
            painter.drawPoint(x, y)
        
        # Camera label
        painter.setPen(QColor(0, 255, 100))
        painter.setFont(QFont("Consolas", 8, QFont.Bold))
        painter.drawText(5, 15, f"CAM #{self.cam_id}")
        
        # Status indicator
        painter.setBrush(QColor(0, 255, 100))
        painter.drawEllipse(self.width()-15, 5, 8, 8)

class SensorHexWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setFixedSize(150, 150)
        self.value = 85
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        painter.fillRect(self.rect(), QColor(10, 15, 10))
        
        # Draw hexagon
        import math
        center_x, center_y = 75, 75
        radius = 50
        points = []
        for i in range(6):
            angle = math.radians(60 * i - 30)
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            points.append((int(x), int(y)))
        
        # Fill hexagon
        painter.setBrush(QColor(0, 255, 100, 30))
        painter.setPen(QPen(QColor(0, 255, 100), 3))
        from PyQt5.QtGui import QPolygon
        from PyQt5.QtCore import QPoint
        polygon = QPolygon([QPoint(x, y) for x, y in points])
        painter.drawPolygon(polygon)
        
        # Inner glow
        painter.setBrush(QColor(0, 255, 100, 100))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(center_x-20, center_y-20, 40, 40)
        
        # Value text
        painter.setPen(QColor(0, 255, 100))
        painter.setFont(QFont("Consolas", 16, QFont.Bold))
        painter.drawText(QRect(center_x-30, center_y-10, 60, 30), Qt.AlignCenter, str(self.value))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DISASTER RESPONSE DRONE - MISSION CONTROL CENTER")
        self.setMinimumSize(1400, 800)
        self.setStyleSheet("background-color: #0a0f0a;")
        
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setSpacing(5)
        main_layout.setContentsMargins(5, 5, 5, 5)
        
        # LEFT PANEL
        left_panel = self.create_left_panel()
        main_layout.addWidget(left_panel, 1)
        
        # CENTER PANEL
        center_panel = self.create_center_panel()
        main_layout.addWidget(center_panel, 3)
        
        # RIGHT PANEL
        right_panel = self.create_right_panel()
        main_layout.addWidget(right_panel, 1)
        
        # Setup timers for animations
        self.setup_timers()
        
    def create_left_panel(self):
        panel = QFrame()
        panel.setStyleSheet("background-color: #0f140f; border: 1px solid #1a3a1a;")
        layout = QVBoxLayout(panel)
        
        # Header
        header = QLabel("MISSION DATA")
        header.setFont(QFont("Consolas", 10, QFont.Bold))
        header.setStyleSheet("color: #00ff64; padding: 5px; background: #0a0f0a;")
        layout.addWidget(header)
        
        # Mission info
        self.sol_label = QLabel("SOL #3039")
        self.sol_label.setFont(QFont("Consolas", 12, QFont.Bold))
        self.sol_label.setStyleSheet("color: #ffaa00; padding: 5px;")
        layout.addWidget(self.sol_label)
        
        self.time_label = QLabel(f"Time: {datetime.now().strftime('%H:%M:%S')}")
        self.time_label.setStyleSheet("color: #00ff64; padding: 3px;")
        layout.addWidget(self.time_label)
        
        # Drone Battery
        layout.addWidget(self.create_label("DRONE BATTERY", "#ffaa00"))
        drone_battery_frame = QFrame()
        drone_battery_frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a; padding: 5px;")
        drone_battery_layout = QVBoxLayout(drone_battery_frame)
        
        self.drone_battery_bar = QProgressBar()
        self.drone_battery_bar.setValue(92)
        self.drone_battery_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #00ff64;
                background: #0a0f0a;
                height: 25px;
                text-align: center;
                color: #00ff64;
                font-weight: bold;
                font-size: 11px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00ff64, stop:1 #00aa44);
            }
        """)
        drone_battery_layout.addWidget(self.drone_battery_bar)
        
        self.drone_voltage_label = QLabel("Voltage: 24.8V | Current: 3.2A")
        self.drone_voltage_label.setStyleSheet("color: #00ff64; font-size: 9px; padding: 2px;")
        drone_battery_layout.addWidget(self.drone_voltage_label)
        
        self.drone_time_label = QLabel("Est. Flight Time: 28 min")
        self.drone_time_label.setStyleSheet("color: #ffaa00; font-size: 9px; padding: 2px;")
        drone_battery_layout.addWidget(self.drone_time_label)
        
        layout.addWidget(drone_battery_frame)
        
        # Rover Battery
        layout.addWidget(self.create_label("ROVER BATTERY", "#ffaa00"))
        rover_battery_frame = QFrame()
        rover_battery_frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a; padding: 5px;")
        rover_battery_layout = QVBoxLayout(rover_battery_frame)
        
        self.rover_battery_bar = QProgressBar()
        self.rover_battery_bar.setValue(78)
        self.rover_battery_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #00aaff;
                background: #0a0f0a;
                height: 25px;
                text-align: center;
                color: #00aaff;
                font-weight: bold;
                font-size: 11px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00aaff, stop:1 #0066aa);
            }
        """)
        rover_battery_layout.addWidget(self.rover_battery_bar)
        
        self.rover_voltage_label = QLabel("Voltage: 48.2V | Current: 5.8A")
        self.rover_voltage_label.setStyleSheet("color: #00aaff; font-size: 9px; padding: 2px;")
        rover_battery_layout.addWidget(self.rover_voltage_label)
        
        self.rover_time_label = QLabel("Est. Operation Time: 4h 12min")
        self.rover_time_label.setStyleSheet("color: #ffaa00; font-size: 9px; padding: 2px;")
        rover_battery_layout.addWidget(self.rover_time_label)
        
        layout.addWidget(rover_battery_frame)
        
        # Meteorological data
        layout.addWidget(self.create_label("METEOROLOGICAL DATA", "#ffaa00"))
        self.meteo_widget = MeteorologicalWidget()
        layout.addWidget(self.meteo_widget)
        
        # Atmospheric gauges
        layout.addWidget(self.create_label("ATMOSPHERIC", "#ffaa00"))
        self.pressure_gauge = self.create_circular_gauge("PRESSURE", 85, "kPa")
        layout.addWidget(self.pressure_gauge)
        
        self.oxygen_gauge = self.create_circular_gauge("OXYGEN", 92, "%")
        layout.addWidget(self.oxygen_gauge)
        
        # Rover status
        layout.addWidget(self.create_label("ROVER STATUS", "#ffaa00"))
        status_grid = QGridLayout()
        status_grid.addWidget(self.create_status_item("CAMERAS", "ONLINE"), 0, 0)
        status_grid.addWidget(self.create_status_item("GPS", "LOCKED"), 0, 1)
        status_grid.addWidget(self.create_status_item("COMMS", "STRONG"), 1, 0)
        status_grid.addWidget(self.create_status_item("MOTORS", "READY"), 1, 1)
        layout.addLayout(status_grid)
        
        # Speed
        layout.addWidget(self.create_label("SPEED", "#ffaa00"))
        self.speed_label = QLabel("3.14 km/h")
        self.speed_label.setStyleSheet("color: #00ff64; font-size: 16px; font-weight: bold; padding: 10px; background: #0a0f0a; border: 1px solid #00ff64;")
        self.speed_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.speed_label)
        
        layout.addStretch()
        return panel
    
    def create_center_panel(self):
        panel = QFrame()
        panel.setStyleSheet("background-color: #0f140f; border: 1px solid #1a3a1a;")
        layout = QVBoxLayout(panel)
        
        # Top section - Results and Radar
        top_layout = QHBoxLayout()
        
        # Results panel
        results = QFrame()
        results.setStyleSheet("background-color: #0a0f0a; border: 1px solid #1a3a1a;")
        results_layout = QVBoxLayout(results)
        results_label = QLabel("RESULTS")
        results_label.setStyleSheet("color: #00ff64; font-weight: bold; padding: 5px;")
        results_layout.addWidget(results_label)
        
        # Add scrollable results
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background: #0a0f0a; border: none;")
        results_content = QWidget()
        results_content_layout = QVBoxLayout(results_content)
        
        for i in range(15):
            result_line = QLabel(f"→ Scan sector {i+1}: Clear | Temp: {20+i}°C | Humidity: {60+i}%")
            result_line.setStyleSheet("color: #00ff64; font-size: 9px; padding: 2px;")
            results_content_layout.addWidget(result_line)
        
        scroll.setWidget(results_content)
        results_layout.addWidget(scroll)
        top_layout.addWidget(results, 2)
        
        # Radar and sensor
        radar_sensor_layout = QVBoxLayout()
        
        # Indicator section
        indicator_layout = QHBoxLayout()
        indicator_layout.addWidget(self.create_label("INDICATOR", "#ffaa00"))
        indicator_layout.addStretch()
        radar_sensor_layout.addLayout(indicator_layout)
        
        self.radar_widget = RadarWidget()
        radar_sensor_layout.addWidget(self.radar_widget)
        
        # Trip info
        trip_frame = QFrame()
        trip_frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a;")
        trip_layout = QVBoxLayout(trip_frame)
        trip_label = QLabel("TRIP INFORMATION")
        trip_label.setStyleSheet("color: #00ff64; font-weight: bold;")
        trip_layout.addWidget(trip_label)
        
        trip_data = QGridLayout()
        trip_data.addWidget(QLabel("DISTANCE:"), 0, 0)
        trip_data.addWidget(QLabel("54.3 km"), 0, 1)
        trip_data.addWidget(QLabel("DURATION:"), 1, 0)
        trip_data.addWidget(QLabel("2h 34m"), 1, 1)
        for i in range(trip_data.count()):
            widget = trip_data.itemAt(i).widget()
            widget.setStyleSheet("color: #00ff64; font-size: 10px;")
        trip_layout.addLayout(trip_data)
        radar_sensor_layout.addWidget(trip_frame)
        
        top_layout.addLayout(radar_sensor_layout, 1)
        
        layout.addLayout(top_layout, 1)
        
        # Middle section - Terrain map
        self.terrain_widget = TerrainMapWidget()
        layout.addWidget(self.terrain_widget, 2)
        
        # Bottom section - Sensor hex and controls
        bottom_layout = QHBoxLayout()
        
        # Sensor hex
        sensor_frame = QFrame()
        sensor_frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a;")
        sensor_layout = QVBoxLayout(sensor_frame)
        sensor_layout.addWidget(self.create_label("SENSOR #0213", "#ffaa00"))
        self.sensor_hex = SensorHexWidget()
        sensor_layout.addWidget(self.sensor_hex)
        sensor_layout.addWidget(self.create_label("Last results", "#00ff64"))
        bottom_layout.addWidget(sensor_frame)
        
        # Command buttons
        cmd_frame = QFrame()
        cmd_frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a;")
        cmd_layout = QVBoxLayout(cmd_frame)
        cmd_layout.addWidget(self.create_label("SEND COMMAND", "#ffaa00"))
        
        cmd_grid = QGridLayout()
        commands = [
            ("24T 43' 43\"", 0, 0), ("-154°", 0, 1), ("Forward", 0, 2), ("24T 43' 43\"", 0, 3),
            ("DIAGNOSTICS", 1, 0, 1, 2), ("SELF-REPAIR", 1, 2, 1, 2)
        ]
        for cmd_text, row, col, *span in commands:
            btn = QPushButton(cmd_text)
            btn.setStyleSheet("""
                QPushButton {
                    background: #1a3a1a;
                    color: #00ff64;
                    border: 1px solid #00ff64;
                    padding: 8px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background: #00ff64;
                    color: #0a0f0a;
                }
            """)
            if span:
                cmd_grid.addWidget(btn, row, col, span[0], span[1])
            else:
                cmd_grid.addWidget(btn, row, col)
        cmd_layout.addLayout(cmd_grid)
        bottom_layout.addWidget(cmd_frame, 2)
        
        # Check section
        check_frame = QFrame()
        check_frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a;")
        check_layout = QVBoxLayout(check_frame)
        check_layout.addWidget(self.create_label("CHECK", "#ffaa00"))
        check_text = QLabel("System diagnostics\nrunning...\n\nAll systems nominal")
        check_text.setStyleSheet("color: #00ff64; font-size: 10px;")
        check_layout.addWidget(check_text)
        check_layout.addStretch()
        bottom_layout.addWidget(check_frame)
        
        layout.addLayout(bottom_layout, 1)
        
        return panel
    
    def create_right_panel(self):
        panel = QFrame()
        panel.setStyleSheet("background-color: #0f140f; border: 1px solid #1a3a1a;")
        layout = QVBoxLayout(panel)
        
        # Header
        header = QLabel("CAMERA CONTROL PANEL")
        header.setFont(QFont("Consolas", 10, QFont.Bold))
        header.setStyleSheet("color: #00ff64; padding: 5px; background: #0a0f0a;")
        layout.addWidget(header)
        
        # Camera grid
        cam_grid = QGridLayout()
        for i in range(8):
            cam = CameraFeedWidget(i+1)
            cam_grid.addWidget(cam, i//2, i%2)
        layout.addLayout(cam_grid)
        
        # Camera info
        layout.addWidget(self.create_label("Camera's Information", "#00ff64"))
        
        # IR Failed buttons
        ir_layout = QGridLayout()
        for i in range(3):
            ir_btn = QPushButton(f"#T{i+12} Failed")
            ir_btn.setStyleSheet("""
                QPushButton {
                    background: #3a1a1a;
                    color: #ff6464;
                    border: 1px solid #ff6464;
                    padding: 5px;
                    font-size: 9px;
                }
            """)
            report_btn = QPushButton("REPORT")
            report_btn.setStyleSheet("""
                QPushButton {
                    background: #1a3a1a;
                    color: #00ff64;
                    border: 1px solid #00ff64;
                    padding: 5px;
                    font-size: 9px;
                }
            """)
            ir_layout.addWidget(ir_btn, i, 0)
            ir_layout.addWidget(report_btn, i, 1)
        layout.addLayout(ir_layout)
        
        # System sections
        sections = [
            ("SOLAR SYSTEM", ["24T 43' 43\"", "-154°", "Forward"]),
            ("DIAGNOSTICS", ["SELF-REPAIR"]),
            ("ANTENNA FOR DATA TRANSMISSION", ["24T 43' 43\"", "-154°", "Forward", "STP-3DS Failed"])
        ]
        
        for section_name, buttons in sections:
            layout.addWidget(self.create_label(section_name, "#ffaa00"))
            section_grid = QGridLayout()
            for idx, btn_text in enumerate(buttons):
                btn = QPushButton(btn_text)
                is_failed = "Failed" in btn_text
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: {'#3a1a1a' if is_failed else '#1a3a1a'};
                        color: {'#ff6464' if is_failed else '#00ff64'};
                        border: 1px solid {'#ff6464' if is_failed else '#00ff64'};
                        padding: 5px;
                        font-size: 9px;
                    }}
                """)
                section_grid.addWidget(btn, idx//2, idx%2)
            
            if section_name == "DIAGNOSTICS":
                diag_btn = QPushButton("DIAGNOSTICS")
                diag_btn.setStyleSheet("""
                    QPushButton {
                        background: #1a3a1a;
                        color: #00ff64;
                        border: 1px solid #00ff64;
                        padding: 8px;
                        font-weight: bold;
                    }
                """)
                section_grid.addWidget(diag_btn, 0, 1)
                
                repair_btn = QPushButton("SELF-REPAIR")
                repair_btn.setStyleSheet("""
                    QPushButton {
                        background: #1a3a1a;
                        color: #00ff64;
                        border: 1px solid #00ff64;
                        padding: 8px;
                        font-weight: bold;
                    }
                """)
                section_grid.addWidget(repair_btn, 1, 0, 1, 2)
            
            layout.addLayout(section_grid)
        
        layout.addStretch()
        return panel
    
    def create_label(self, text, color):
        label = QLabel(text)
        label.setStyleSheet(f"color: {color}; font-weight: bold; padding: 5px; font-size: 10px;")
        return label
    
    def create_circular_gauge(self, name, value, unit):
        frame = QFrame()
        frame.setFixedHeight(80)
        frame.setStyleSheet("background: #0a0f0a; border: 1px solid #1a3a1a;")
        return frame
    
    def create_status_item(self, name, status):
        label = QLabel(f"{name}\n{status}")
        label.setStyleSheet("color: #00ff64; font-size: 9px; padding: 5px; background: #0a0f0a; border: 1px solid #1a3a1a;")
        label.setAlignment(Qt.AlignCenter)
        return label
    
    def setup_timers(self):
        # Update time
        self.time_timer = QTimer()
        self.time_timer.timeout.connect(self.update_time)
        self.time_timer.start(1000)
        
        # Update radar
        self.radar_timer = QTimer()
        self.radar_timer.timeout.connect(self.update_radar)
        self.radar_timer.start(50)
        
        # Update battery
        self.battery_timer = QTimer()
        self.battery_timer.timeout.connect(self.update_battery)
        self.battery_timer.start(5000)
    
    def update_time(self):
        self.time_label.setText(f"Time: {datetime.now().strftime('%H:%M:%S')}")
    
    def update_radar(self):
        self.radar_widget.angle = (self.radar_widget.angle + 2) % 360
        self.radar_widget.update()
    
    def update_battery(self):
        # Update drone battery
        drone_current = self.drone_battery_bar.value()
        if drone_current > 10:
            new_drone = drone_current - random.randint(0, 1)
            self.drone_battery_bar.setValue(new_drone)
            
            # Update drone voltage and time
            voltage = 24.8 - (92 - new_drone) * 0.05
            current = 3.2 + (92 - new_drone) * 0.02
            self.drone_voltage_label.setText(f"Voltage: {voltage:.1f}V | Current: {current:.1f}A")
            
            flight_time = int(new_drone * 0.3)
            self.drone_time_label.setText(f"Est. Flight Time: {flight_time} min")
            
            # Change color if low
            if new_drone < 30:
                self.drone_battery_bar.setStyleSheet("""
                    QProgressBar {
                        border: 1px solid #ff6464;
                        background: #0a0f0a;
                        height: 25px;
                        text-align: center;
                        color: #ff6464;
                        font-weight: bold;
                        font-size: 11px;
                    }
                    QProgressBar::chunk {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #ff6464, stop:1 #aa4444);
                    }
                """)
        
        # Update rover battery
        rover_current = self.rover_battery_bar.value()
        if rover_current > 10:
            new_rover = rover_current - random.randint(0, 1)
            self.rover_battery_bar.setValue(new_rover)
            
            # Update rover voltage and time
            voltage = 48.2 - (78 - new_rover) * 0.08
            current = 5.8 + (78 - new_rover) * 0.03
            self.rover_voltage_label.setText(f"Voltage: {voltage:.1f}V | Current: {current:.1f}A")
            
            hours = int(new_rover * 0.05)
            minutes = int((new_rover * 0.05 - hours) * 60)
            self.rover_time_label.setText(f"Est. Operation Time: {hours}h {minutes}min")
            
            # Change color if low
            if new_rover < 30:
                self.rover_battery_bar.setStyleSheet("""
                    QProgressBar {
                        border: 1px solid #ff6464;
                        background: #0a0f0a;
                        height: 25px;
                        text-align: center;
                        color: #ff6464;
                        font-weight: bold;
                        font-size: 11px;
                    }
                    QProgressBar::chunk {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #ff6464, stop:1 #aa4444);
                    }
                """)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
