import os
from pydub import AudioSegment
from pydub.playback import play

def chunk_mp3(input_path: str, chunk_mins: float = 1, output_dir: str = './sound_output', time_in='ms', output_filename: str=None):
    audio = AudioSegment.from_mp3(input_path)

    chunk_ms = int(chunk_mins * 60 * 1000)

    if output_dir is None:
        output_dir = os.path.dirname(os.path.abspath(input_path))
    os.makedirs(output_dir, exist_ok=True)

    total_ms = len(audio)

    chunk = audio[:800]
    if output_filename is None:
        output_filename = 'output'

    chunk.export(f"{output_dir}/{output_filename}.mp3", format='mp3')

    

chunk_mp3('./sound_input/vizion_on.mp3', 0.1, './sound_output', output_filename='vizion_mic_on')


    



