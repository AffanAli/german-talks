class VocabWord {
  final int id;
  final String word;
  final String level;
  final String pos;
  final List<String> english;
  final String? ipa;

  VocabWord({
    required this.id,
    required this.word,
    required this.level,
    required this.pos,
    required this.english,
    this.ipa,
  });

  factory VocabWord.fromJson(Map<String, dynamic> json) {
    return VocabWord(
      id: json['id'],
      word: json['word'],
      level: json['level'],
      pos: json['pos'],
      english: List<String>.from(json['english']),
      ipa: json['ipa'],
    );
  }
}
