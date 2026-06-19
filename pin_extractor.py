def pin_extractor(poems):
    final_result = []
    
    for poem in poems:
        result = ""
        
        lines = poem.split("\n")
        
        for line_index, line in enumerate(lines):
            words = line.split()
            
            if len(words) > line_index:
                result += str(len(words[line_index]))
            else:
                result += "0"
                
        final_result.append(result)
            
    return final_result


poem1 = """Lorem ipsum dolor sit amet\n consectetur adipiscing elit\n Nulla eget nulla ut est\n facilisis sodales a eget\n augue."""
poem2 = """Ut pharetra est id lacus euismod\n eu gravida lectus rutrum\n Donec sollicitudin diam a risus ultrices\n sit amet mattis purus ultricies."""
poem3 = """Proin sed faucibus magna\n vel hendrerit justo\n Morbi sit amet blandit dolor"""


print(pin_extractor([poem1,poem2,poem3]))
