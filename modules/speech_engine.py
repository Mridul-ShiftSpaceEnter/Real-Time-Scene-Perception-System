"""
Speech Engine Module
Handles text-to-speech output with threading
"""

import pyttsx3
import threading
import queue
import config


class SpeechEngine:
    """Thread-safe text-to-speech engine"""
    
    def __init__(self):
        self.engine = pyttsx3.init()
        
        self.engine.setProperty('rate', config.SPEECH_RATE)
        self.engine.setProperty('volume', config.SPEECH_VOLUME)
        
        voices = self.engine.getProperty('voices')
        if voices:
            voice_index = 1 if len(voices) > 1 else 0
            self.engine.setProperty('voice', voices[voice_index].id)
        
        self.speech_queue = queue.Queue()
        self.is_running = True
        
        self.worker_thread = threading.Thread(target=self._speech_worker, daemon=True)
        self.worker_thread.start()
        
        print("✓ Speech engine initialized")
    
    def _speech_worker(self):
        """Background worker that processes speech queue"""
        while self.is_running:
            try:
                text = self.speech_queue.get(timeout=0.5)
                if text:
                    self.engine.say(text)
                    self.engine.runAndWait()
                self.speech_queue.task_done()
            except queue.Empty:
                continue
            except Exception as e:
                print(f"Speech error: {e}")
    
    def speak(self, text, priority=False):
        """Add text to speech queue"""
        if priority:
            while not self.speech_queue.empty():
                try:
                    self.speech_queue.get_nowait()
                except queue.Empty:
                    break
        
        self.speech_queue.put(text)
    
    def speak_detection(self, class_name, direction, is_urgent=False):
        """Speak object detection in natural language"""
        if is_urgent:
            text = f"Warning! {class_name} {direction}"
        else:
            text = f"{class_name} {direction}"
        
        self.speak(text, priority=is_urgent)
    
    def set_rate(self, rate):
        """Adjust speech rate"""
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        """Adjust volume"""
        self.engine.setProperty('volume', volume)
    
    def is_speaking(self):
        """Check if currently speaking"""
        return not self.speech_queue.empty()
    
    def clear_queue(self):
        """Clear all pending speech"""
        while not self.speech_queue.empty():
            try:
                self.speech_queue.get_nowait()
            except queue.Empty:
                break
    
    def shutdown(self):
        """Clean shutdown of speech engine"""
        self.is_running = False
        self.clear_queue()
        if self.worker_thread.is_alive():
            self.worker_thread.join(timeout=2)
        print("✓ Speech engine shutdown")