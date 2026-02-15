import 'package:flutter/material.dart';
import 'models/vocab_word.dart';
import 'services/vocab_loader.dart';
import 'widgets/flash_card.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'German FlashCards',
      theme: ThemeData(primarySwatch: Colors.blue),
      home: FlashCardScreen(),
    );
  }
}

class FlashCardScreen extends StatefulWidget {
  @override
  _FlashCardScreenState createState() => _FlashCardScreenState();
}

class _FlashCardScreenState extends State<FlashCardScreen> {
  List<VocabWord> _words = [];
  int _currentIndex = 0;
  bool _loading = true;

  @override
  void initState() {
    super.initState();
    _loadWords();
  }

  void _loadWords() async {
    final words = await VocabLoader.loadLevel("A1");
    setState(() {
      _words = words;
      _loading = false;
    });
  }

  void _nextWord() {
    setState(() {
      _currentIndex = (_currentIndex + 1) % _words.length;
    });
  }

  @override
  Widget build(BuildContext context) {
    if (_loading) {
      return Scaffold(
        appBar: AppBar(title: Text("German FlashCards")),
        body: Center(child: CircularProgressIndicator()),
      );
    }

    return Scaffold(
      appBar: AppBar(title: Text("German FlashCards (A1)")),
      body: Column(
        children: [
          FlashCard(vocab: _words[_currentIndex]),
          SizedBox(height: 20),
          ElevatedButton(onPressed: _nextWord, child: Text("Next Word"))
        ],
      ),
    );
  }
}
