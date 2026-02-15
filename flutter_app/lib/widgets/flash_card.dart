import 'package:flutter/material.dart';
import '../models/vocab_word.dart';

class FlashCard extends StatefulWidget {
  final VocabWord vocab;

  const FlashCard({Key? key, required this.vocab}) : super(key: key);

  @override
  _FlashCardState createState() => _FlashCardState();
}

class _FlashCardState extends State<FlashCard> {
  final TextEditingController _controller = TextEditingController();
  String? _feedback;

  void _checkAnswer() {
    final input = _controller.text.trim().toLowerCase();
    final correctAnswers = widget.vocab.english.map((e) => e.toLowerCase());
    setState(() {
      if (correctAnswers.contains(input)) {
        _feedback = "✅ Correct!";
      } else {
        _feedback =
            "❌ Wrong! Correct: ${widget.vocab.english.join(', ')}";
      }
    });
  }

  void _clear() {
    setState(() {
      _controller.clear();
      _feedback = null;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: EdgeInsets.all(16),
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text(
              widget.vocab.word,
              style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold),
            ),
            if (widget.vocab.ipa != null)
              Text(
                "/${widget.vocab.ipa}/",
                style: TextStyle(fontSize: 16, color: Colors.grey[700]),
              ),
            SizedBox(height: 20),
            TextField(
              controller: _controller,
              decoration: InputDecoration(
                labelText: "Type English meaning",
                border: OutlineInputBorder(),
              ),
              onSubmitted: (_) => _checkAnswer(),
            ),
            SizedBox(height: 10),
            ElevatedButton(
              onPressed: _checkAnswer,
              child: Text("Check Answer"),
            ),
            if (_feedback != null) ...[
              SizedBox(height: 10),
              Text(
                _feedback!,
                style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    color: _feedback!.startsWith("✅")
                        ? Colors.green
                        : Colors.red),
              ),
              TextButton(onPressed: _clear, child: Text("Next Word"))
            ]
          ],
        ),
      ),
    );
  }
}
