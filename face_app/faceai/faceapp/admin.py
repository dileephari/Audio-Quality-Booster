from django.contrib import admin
from .models import AudioFile, ProcessedAudio

@admin.register(AudioFile)
class AudioFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'uploaded_at', 'file')
    search_fields = ('title',)
    list_filter = ('uploaded_at',)
    ordering = ('-uploaded_at',)

@admin.register(ProcessedAudio)
class ProcessedAudioAdmin(admin.ModelAdmin):
    list_display = ('id', 'original_file', 'processed_file', 'processed_at')
    search_fields = ('original_file__title',)
    list_filter = ('processed_at',)
    ordering = ('-processed_at',)
