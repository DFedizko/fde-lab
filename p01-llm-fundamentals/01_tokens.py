import tiktoken

encoding = tiktoken.get_encoding("o200k_base")

email_en = "Congratulations! We are pleased to inform you that you have successfully passed the initial screening for the Software Engineer position at BrightStack Technologies. Our recruitment team was impressed with your experience and technical background. We would like to invite you to the next stage of the selection process, where you will have the opportunity to meet with our engineering team and discuss the role in more detail. Further details about scheduling will be shared shortly."
email_pt = "Parabéns! Temos o prazer de informar que você foi aprovado na etapa inicial de seleção para a vaga de Engenheiro de Software na BrightStack Technologies. Nossa equipe de recrutamento ficou impressionada com sua experiência e formação técnica. Gostaríamos de convidá-lo para a próxima etapa do processo seletivo, na qual você terá a oportunidade de conhecer nossa equipe de engenharia e discutir a vaga em mais detalhes. Em breve, compartilharemos mais informações sobre o agendamento."

email_en_tokens = encoding.encode(email_en)
email_en_num_tokens = len(email_en_tokens)
email_en_num_words = len(email_en.split())
email_pt_tokens = encoding.encode(email_pt)
email_pt_num_tokens = len(email_pt_tokens)
email_pt_num_words = len(email_pt.split())

print("\nToken IDs:", email_en_tokens)
print("Number of tokens:", email_en_num_tokens)
print("Number of words:", email_en_num_words)
print("Decoded text:", encoding.decode(email_en_tokens))

print("\nToken IDs:", email_pt_tokens)
print("Number of tokens:", email_pt_num_tokens)
print("Number of words:", email_pt_num_words)
print("Decoded text:", encoding.decode(email_pt_tokens))
