import 'dart:convert';
import 'package:flutter/services.dart';
import '../models/vocab_word.dart';

class VocabLoader {
  static Future<List<VocabWord>> loadLevel(String level) async {
    final data = await rootBundle.loadString(
        'assets/data/vocab/german_vocab_$level.json');
    final List<dynamic> jsonResult = json.decode(data);
    return jsonResult.map((e) => VocabWord.fromJson(e)).toList();
  }
}
