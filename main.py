"""
Real-Time Scene Perception and Multi-Modal Interpretation System
Main Application - Updated for Gradio 6.0
"""

import cv2
import gradio as gr
import numpy as np
import time
from pathlib import Path

from modules import SystemHealthMonitor, ObjectDetector, SpatialMapper, SpeechEngine
import config


class ScenePerceptionSystem:
    """Main system orchestrator"""
    
    def __init__(self):
        print("\n🔍 Initializing Real-Time Scene Perception System...\n")
        monitor = SystemHealthMonitor()
        if not monitor.run_all_checks():
            raise RuntimeError("System health checks failed. Please fix errors above.")
        
        self.detector = ObjectDetector()
        self.speech = SpeechEngine()
        self.spatial_mapper = None
        
        self.is_running = False
        self.paused = False
        self.stats = {
            'frames_processed': 0,
            'objects_detected': 0,
            'announcements_made': 0
        }
        
        self.transcript = []
        self.max_transcript_lines = 50
    
    def process_frame(self, frame):
        """Main processing pipeline for each frame"""
        if frame is None:
            return None, "No camera feed", "System idle"
        
        if self.paused:
            return frame, "\n".join(self.transcript[-10:]), self._format_stats()
        
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        
        if self.spatial_mapper is None:
            self.spatial_mapper = SpatialMapper(frame_bgr.shape[1])
        
        current_time = time.time()
        
        detections = self.detector.detect(frame_bgr, current_time)
        
        if detections:
            detections = self.spatial_mapper.add_spatial_info(detections)
            self.stats['objects_detected'] += len(detections)
            
            for det in detections:
                should_announce = self.detector.should_announce(
                    det['class'], 
                    current_time, 
                    det['is_urgent']
                )
                
                if should_announce:
                    self.speech.speak_detection(
                        det['class'],
                        det['direction'],
                        det['is_urgent']
                    )
                    
                    urgency_marker = "⚠️ " if det['is_urgent'] else ""
                    transcript_entry = f"{urgency_marker}{det['class'].upper()} {det['direction']}"
                    self._add_to_transcript(transcript_entry)
                    
                    self.stats['announcements_made'] += 1
        
        self.detector.cleanup_old_objects(current_time)
        
        annotated_frame = self.detector.draw_detections(frame_bgr, detections)
        
        if config.SHOW_FPS:
            fps_text = f"FPS: {self._calculate_fps():.1f}"
            cv2.putText(annotated_frame, fps_text, (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        obj_count_text = f"Objects: {len(detections)}"
        cv2.putText(annotated_frame, obj_count_text, (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
        
        self.stats['frames_processed'] += 1
        
        return (
            annotated_frame_rgb,
            "\n".join(self.transcript[-10:]),
            self._format_stats()
        )
    
    def _add_to_transcript(self, text):
        """Add entry to transcript log"""
        timestamp = time.strftime("%H:%M:%S")
        entry = f"[{timestamp}] {text}"
        self.transcript.append(entry)
        
        if len(self.transcript) > self.max_transcript_lines:
            self.transcript = self.transcript[-self.max_transcript_lines:]
    
    def _calculate_fps(self):
        """Simple FPS calculation"""
        return config.FPS_TARGET / config.FRAME_SKIP
    
    def _format_stats(self):
        """Format statistics for display"""
        return f"""📊 System Statistics
━━━━━━━━━━━━━━━━━━━━
Frames Processed: {self.stats['frames_processed']}
Objects Detected: {self.stats['objects_detected']}
Announcements: {self.stats['announcements_made']}
Status: {'⏸️ PAUSED' if self.paused else '▶️ RUNNING'}
"""
    
    def toggle_pause(self):
        """Toggle pause state"""
        self.paused = not self.paused
        status = "⏸️ System Paused" if self.paused else "▶️ System Resumed"
        self._add_to_transcript(status)
        return status
    
    def adjust_speech_rate(self, rate):
        """Adjust TTS speed"""
        self.speech.set_rate(int(rate))
        return f"Speech rate: {int(rate)} WPM"
    
    def reset_stats(self):
        """Reset statistics"""
        self.stats = {
            'frames_processed': 0,
            'objects_detected': 0,
            'announcements_made': 0
        }
        self.transcript = []
        return "Statistics reset"
    
    def shutdown(self):
        """Clean shutdown"""
        self.speech.shutdown()
        print("\n✓ System shutdown complete")


def create_ui(system):
    """Create Gradio interface (Gradio 6.0 compatible)"""
    
    interface = gr.Blocks(title="Scene Perception System")
    
    with interface:
        
        gr.HTML("""
        <div style="text-align: center; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 10px; margin-bottom: 20px;">
            <h1>🎥 Real-Time Scene Perception System</h1>
            <p>Multi-Modal AI for Environmental Understanding</p>
            <p style="font-size: 0.9em; opacity: 0.9;">
                Dual-Layer Architecture: Reflex Processing + Cognitive Analysis
            </p>
        </div>
        """)
        
        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown("### 📹 Live Camera Feed")
                
                camera_input = gr.Image(
                    sources=["webcam"],
                    streaming=True,
                    label="Camera Input",
                    type="numpy"
                )
                
                video_output = gr.Image(
                    label="Scene Analysis with Detections",
                    streaming=True,
                    type="numpy"
                )
                
                with gr.Row():
                    pause_btn = gr.Button("⏸️ Pause/Resume", variant="primary")
                    reset_btn = gr.Button("🔄 Reset Stats", variant="secondary")
            
            with gr.Column(scale=1):
                gr.Markdown("### ⚙️ System Controls")
                
                speech_rate_slider = gr.Slider(
                    minimum=100,
                    maximum=200,
                    value=config.SPEECH_RATE,
                    step=10,
                    label="Speech Rate (WPM)",
                    info="Adjust announcement speed"
                )
                
                gr.Markdown("### 📊 System Status")
                stats_display = gr.Textbox(
                    label="Statistics",
                    lines=6,
                    value=system._format_stats()
                )
                
                gr.Markdown("### 📝 Announcement Log")
                transcript_display = gr.Textbox(
                    label="Recent Announcements",
                    lines=10,
                    value="System initialized. Waiting for camera feed..."
                )
        
        with gr.Accordion("ℹ️ System Information", open=False):
            gr.Markdown(f"""
            ### Architecture Overview
            
            **Reflex Layer (Real-Time)**
            - Object Detection: {config.YOLO_MODEL}
            - Confidence Threshold: {config.CONFIDENCE_THRESHOLD}
            - Frame Processing: Every {config.FRAME_SKIP} frames
            - Temporal Gating: {config.ANNOUNCEMENT_COOLDOWN}s cooldown
            
            **Spatial Awareness**
            - 3-Zone Mapping: Left / Center / Right
            - Proximity Detection: Area ratio > {config.URGENCY_THRESHOLD}
            
            **Priority Objects**
            {', '.join(config.PRIORITY_CLASSES)}
            
            **Output Modalities**
            - 🎤 Audio: Real-time TTS announcements
            - 👁️ Visual: Bounding boxes with labels
            - 📄 Text: Scrolling transcript log
            """)
        
        with gr.Accordion("🎯 Usage Instructions", open=False):
            gr.Markdown("""
            ### Quick Start Guide
            
            1. **Allow Camera Access**: Browser will request camera permission
            2. **Point Camera**: Aim at objects you want to detect
            3. **Listen**: System announces detected objects with spatial awareness
            4. **Adjust Settings**: Use speech rate slider as needed
            5. **Pause**: Click pause button to temporarily stop announcements
            
            ### Tips for Best Results
            - 💡 Ensure good lighting
            - 📏 Stay 2-6 feet from objects
            - 🎯 Point camera directly at objects of interest
            - 🔇 Use headphones in noisy environments
            - ⏸️ Pause during conversations
            """)
        
        # Event handlers
        camera_input.stream(
            fn=system.process_frame,
            inputs=[camera_input],
            outputs=[video_output, transcript_display, stats_display],
            show_progress=False
        )
        
        pause_btn.click(
            fn=system.toggle_pause,
            outputs=[transcript_display]
        )
        
        speech_rate_slider.change(
            fn=system.adjust_speech_rate,
            inputs=[speech_rate_slider],
            outputs=[transcript_display]
        )
        
        reset_btn.click(
            fn=system.reset_stats,
            outputs=[transcript_display]
        )
    
    return interface


def main():
    """Main entry point"""
    try:
        system = ScenePerceptionSystem()
        interface = create_ui(system)
        
        print("\n" + "="*60)
        print("🚀 LAUNCHING WEB INTERFACE")
        print("="*60)
        print("\nThe system will open in your default browser.")
        print("If it doesn't open automatically, go to: http://localhost:7860")
        print("\nPress Ctrl+C to stop the system.\n")
        
        interface.launch(
            server_name="0.0.0.0",
            server_port=7860,
            share=False,
            inbrowser=True
        )
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Shutdown signal received...")
        system.shutdown()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n👋 Thank you for using Scene Perception System\n")


if __name__ == "__main__":
    main()