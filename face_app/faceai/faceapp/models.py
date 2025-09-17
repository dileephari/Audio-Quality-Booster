from django.db import models

class AudioFile(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='audios/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class ProcessedAudio(models.Model):
    original_file = models.ForeignKey(AudioFile, on_delete=models.CASCADE)
    processed_file = models.FileField(upload_to='processed_audios/')
    processed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Processed: {self.original_file.title}"
