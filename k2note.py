import xml.etree.ElementTree as ET
import random
from typing import List, Tuple

def piano_key_to_note(key_number: int) -> Tuple[str, int, str]:
    """
    将钢琴键编号(1-88)转换为音符信息
    
    Args:
        key_number: 钢琴键编号 (1-88)
    
    Returns:
        Tuple: (step, octave, accidental) 音符名称, 八度, 变音记号
    """
    if not 1 <= key_number <= 88:
        raise ValueError("钢琴键编号必须在1-88之间")
    
    # 钢琴键与音符的映射
    # 键1: A0, 键88: C8
    note_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    
    # 计算对应的MIDI编号 (键1 = 21, 键88 = 108)
    midi_number = key_number + 20
    
    # 计算八度和音符名称
    octave = (midi_number - 12) // 12
    note_index = midi_number % 12
    
    note_name = note_names[note_index]
    
    # 分离音符名称和变音记号
    if '#' in note_name:
        step = note_name.replace('#', '')
        accidental = 'sharp'
    else:
        step = note_name
        accidental = None
    
    return (step, octave, accidental)

def generate_piano_notes_tuple(key_numbers: List[int], 
                             durations: List[int] = None,
                             note_types: List[str] = None) -> List[Tuple]:
    """
    生成钢琴音符元组列表
    
    Args:
        key_numbers: 钢琴键编号列表 (1-88)
        durations: 时值列表 (可选)
        note_types: 音符类型列表 (可选)
    
    Returns:
        List[Tuple]: 音符信息元组列表
    """
    notes = []
    
    for i, key_num in enumerate(key_numbers):
        step, octave, accidental = piano_key_to_note(key_num)
        
        # 默认值
        duration = durations[i] if durations and i < len(durations) else 1
        note_type = note_types[i] if note_types and i < len(note_types) else "quarter"
        
        note_tuple = (
            step,          # 音符名称 (C, D, E, etc.)
            octave,        # 八度
            accidental,    # 变音记号 (None, 'sharp', 'flat')
            duration,      # 时值
            note_type,     # 音符类型 ('whole', 'half', 'quarter', etc.)
            key_num        # 原始钢琴键编号
        )
        
        notes.append(note_tuple)
    
    return notes

def create_musicxml_from_notes(notes: List[Tuple], output_file: str = "piano_music.xml"):
    """
    从音符元组创建MusicXML文件
    
    Args:
        notes: 音符元组列表
        output_file: 输出文件名
    """
    # 创建根元素
    score_partwise = ET.Element("score-partwise", version="4.0")
    
    # 添加基本信息
    identification = ET.SubElement(score_partwise, "identification")
    creator = ET.SubElement(identification, "creator", type="composer")
    creator.text = "先锋音乐生成器"
    
    # 添加乐器列表
    part_list = ET.SubElement(score_partwise, "part-list")
    score_part = ET.SubElement(part_list, "score-part", id="P1")
    score_instrument = ET.SubElement(score_part, "score-instrument", id="P1-I1")
    instrument_name = ET.SubElement(score_instrument, "instrument-name")
    instrument_name.text="Piano (2)"

    part_name = ET.SubElement(score_part, "part-name")
    part_name.text = "Piano"
    
    # 添加钢琴部分
    part = ET.SubElement(score_partwise, "part", id="P1")
    
    # 创建小节
    measure = ET.SubElement(part, "measure", number="1")
    
    # 添加属性
    attributes = ET.SubElement(measure, "attributes")
    divisions = ET.SubElement(attributes, "divisions")
    divisions.text = "1"
    
    # 调号
    key = ET.SubElement(attributes, "key")
    fifths = ET.SubElement(key, "fifths")
    fifths.text = "0"
    
    # 拍号
    time = ET.SubElement(attributes, "time")
    beats = ET.SubElement(time, "beats")
    beats.text = "4"
    beat_type = ET.SubElement(time, "beat-type")
    beat_type.text = "4"
    staves = ET.SubElement(attributes, "staves")
    staves.text="2"
    # 谱号
    clef = ET.SubElement(attributes, "clef",number = "1")
    sign = ET.SubElement(clef, "sign")
    sign.text = "G"
    line = ET.SubElement(clef, "line")
    line.text = "2"
    clef = ET.SubElement(attributes, "clef",number = "2")
    sign = ET.SubElement(clef, "sign")
    sign.text = "F"
    line = ET.SubElement(clef, "line")
    line.text = "4"
    # 添加音符
    timenow = 0
    for i,(step, octave, accidental, duration, note_type, key_num) in enumerate(notes):
        if(timenow % 4 == 0):
            measure = ET.SubElement(part, "measure", number=str(int(timenow/4)+ 1))
        note = ET.SubElement(measure, "note")
        if(random.randint(0, 1)):
            chord = ET.SubElement(note, "chord")
        pitch = ET.SubElement(note, "pitch")



        step_elem = ET.SubElement(pitch, "step")
        step_elem.text = step
        
        octave_elem = ET.SubElement(pitch, "octave")
        octave_elem.text = str(octave)
        
        # 添加变音记号
        if accidental:
            alter_elem = ET.SubElement(pitch, "alter")
            alter_elem.text = "1" if accidental == "sharp" else "-1"
            
            accidental_elem = ET.SubElement(note, "accidental")
            accidental_elem.text = accidental
        
        duration_elem = ET.SubElement(note, "duration")
        duration_elem.text = str(duration)
        instrument = ET.SubElement(note, "instrument",id="P1-I1")
        staff = ET.SubElement(note, "staff")
        voice = ET.SubElement(note, "voice")

        if(octave>=4):
            staff.text="1"
            voice.text="1"
        else:
            staff.text="2"
            voice.text="2"

        type_elem = ET.SubElement(note, "type")
        type_elem.text = note_type
        beam =ET.SubElement(note, "beam",number="1")
        beam.text="continue"
        # 添加符杆
        stem = ET.SubElement(note, "stem")
        stem.text = "up"
        timenow = timenow + float(duration)
    # 美化XML
    def indent(elem, level=0):
        i = "\n" + level * "  "
        if len(elem):
            if not elem.text or not elem.text.strip():
                elem.text = i + "  "
            if not elem.tail or not elem.tail.strip():
                elem.tail = i
            for child in elem:
                indent(child, level + 1)
            if not child.tail or not child.tail.strip():
                child.tail = i
        else:
            if level and (not elem.tail or not elem.tail.strip()):
                elem.tail = i
    
    indent(score_partwise)
    
    # 写入文件
    tree = ET.ElementTree(score_partwise)
    tree.write(output_file, encoding="utf-8", xml_declaration=True)
    print(f"MusicXML文件已创建: {output_file}")

def generate_random_piano_notes(num_notes: int = 16, 
                               key_range: Tuple[int, int] = (21, 68)) -> List[Tuple]:
    """
    生成随机钢琴音符元组
    
    Args:
        num_notes: 音符数量
        key_range: 钢琴键范围 (默认: 21-68, 中央C附近)
    
    Returns:
        List[Tuple]: 随机音符元组列表
    """
    key_numbers = [random.randint(key_range[0], key_range[1]) for _ in range(num_notes)]
    
    # 随机时值和类型
    option = ["16th","eighth", "quarter", "half", "whole"]
    durations =[0 for _ in range(num_notes)]
    wt= [80,60, 0.1, 0.2, 0.2]
    note_types = [random.choices(option,weights=wt)[0] for _ in range(num_notes)]
    for i in range(num_notes):
        if note_types[i] == "whole":
            durations[i] = 4
        elif note_types[i] == "half":
            durations[i] = 2
        elif note_types[i] == "quarter":
            durations[i] = 1
        elif note_types[i] == "eighth":
            durations[i] = 0.5
        elif note_types[i] == "16th":
            durations[i] = 0.25

    return generate_piano_notes_tuple(key_numbers, durations, note_types)

# 示例使用
if __name__ == "__main__":
    # 示例1: 特定钢琴键序列

    
    # 示例2: 随机生成音符
    print("\n=== 示例2: 随机钢琴音符 ===")
    random_notes = generate_random_piano_notes(1000)
    
    for i, note in enumerate(random_notes):
        step, octave, accidental, duration, note_type, key_num = note
        accidental_str = f" ({accidental})" if accidental else ""
        print(f"音符{i+1}: 键{key_num} = {step}{octave}{accidental_str}")
    
    create_musicxml_from_notes(random_notes, "random_piano.xml")